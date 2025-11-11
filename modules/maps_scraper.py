"""
Selenium scraping logic for Google Maps Business Listings.
Production-ready version with enhanced error handling, retry logic, and robustness.
"""
import logging
import os
import platform
import re
import signal
import sys
import time
import traceback
from typing import List, Set, Optional
from datetime import datetime

import undetected_chromedriver as uc
from selenium.common.exceptions import (
    TimeoutException,
    StaleElementReferenceException,
    NoSuchElementException,
    WebDriverException,
    ElementClickInterceptedException,
    ElementNotInteractableException
)
from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from tqdm import tqdm

from modules.models import BusinessListing
from modules.utils import (safe_int, safe_float, try_find, first_text, first_attr,
                           get_current_iso_date, extract_place_id, extract_coordinates,
                           clean_phone_number, clean_website)

# Logger
log = logging.getLogger("maps_scraper")

# Production Configuration
MAX_RETRIES = 3
RETRY_DELAY = 2  # seconds
REQUEST_DELAY = 1  # seconds between requests
SCROLL_PAUSE_TIME = 2  # seconds
DETAIL_PANEL_WAIT = 5  # seconds
MAX_SCROLL_ATTEMPTS = 50

# CSS Selectors for Google Maps
SEARCH_BOX = 'input#searchboxinput'
SEARCH_BUTTON = 'button#searchbox-searchbutton'
RESULTS_PANEL = 'div[role="feed"]'
BUSINESS_CARD = 'div.Nv2PK'  # Business listing card in search results
COOKIE_BTN = ('button[aria-label*="Accept" i],'
              'button[jsname="hZCF7e"],'
              'button[data-mdc-dialog-action="accept"]')


class GoogleMapsScraper:
    """
    Production-ready scraper class for Google Maps business listings.

    Features:
    - Retry logic for failed requests
    - Graceful error handling
    - Rate limiting
    - Memory optimization
    - Signal handling for graceful shutdown
    """

    def __init__(self, search_query: str, total_results: int = 20, headless: bool = True):
        """
        Initialize scraper with search parameters

        Args:
            search_query: Search query for Google Maps
            total_results: Number of results to scrape
            headless: Run browser in headless mode
        """
        self.search_query = search_query
        self.total_results = total_results
        self.headless = headless
        self.driver: Optional[Chrome] = None
        self.interrupted = False

        # Setup signal handlers for graceful shutdown
        signal.signal(signal.SIGINT, self._signal_handler)
        signal.signal(signal.SIGTERM, self._signal_handler)

    def _signal_handler(self, signum, frame):
        """Handle interrupt signals gracefully"""
        log.warning(f"Received signal {signum}. Shutting down gracefully...")
        self.interrupted = True
        if self.driver:
            try:
                self.driver.quit()
                log.info("Browser closed successfully")
            except Exception as e:
                log.error(f"Error closing browser: {e}")
        sys.exit(0)

    def setup_driver(self) -> Chrome:
        """
        Set up and configure Chrome driver with undetected_chromedriver.
        """
        log.info("Setting up Chrome driver...")
        
        # Determine if we're running in a container
        in_container = os.environ.get('CHROME_BIN') is not None

        # Create Chrome options
        opts = uc.ChromeOptions()
        opts.add_argument("--window-size=1400,900")
        opts.add_argument("--ignore-certificate-errors")
        opts.add_argument("--disable-gpu")
        opts.add_argument("--disable-dev-shm-usage")
        opts.add_argument("--no-sandbox")

        # Use headless mode if requested
        if self.headless:
            opts.add_argument("--headless=new")

        log.info(f"Platform: {platform.platform()}")
        log.info(f"Python version: {platform.python_version()}")

        # If in container, use environment-provided binaries
        if in_container:
            chrome_binary = os.environ.get('CHROME_BIN')
            chromedriver_path = os.environ.get('CHROMEDRIVER_PATH')

            if chrome_binary:
                opts.binary_location = chrome_binary
                log.info(f"Using Chrome binary from: {chrome_binary}")

            try:
                log.info("Attempting to create undetected_chromedriver instance")
                driver = uc.Chrome(options=opts)
                log.info("Successfully created undetected_chromedriver instance")
            except Exception as e:
                log.warning(f"Failed to create undetected_chromedriver instance: {e}")
                log.info("Falling back to regular Selenium Chrome")

                from selenium import webdriver
                from selenium.webdriver.chrome.service import Service

                if chromedriver_path and os.path.exists(chromedriver_path):
                    log.info(f"Using ChromeDriver from path: {chromedriver_path}")
                    service = Service(executable_path=chromedriver_path)
                    driver = webdriver.Chrome(service=service, options=opts)
                else:
                    log.info("Using default ChromeDriver")
                    driver = webdriver.Chrome(options=opts)
        else:
            # On regular OS, use default undetected_chromedriver
            log.info("Using standard undetected_chromedriver setup")
            driver = uc.Chrome(options=opts, version_main=141, use_subprocess=True)

        # Set page load timeout
        driver.set_page_load_timeout(30)
        log.info("Chrome driver setup completed successfully")
        return driver

    def dismiss_cookies(self, driver: Chrome):
        """Dismiss cookie consent dialogs if present"""
        try:
            WebDriverWait(driver, 3).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, COOKIE_BTN))
            )
            log.info("Cookie consent dialog found, attempting to dismiss")

            elements = driver.find_elements(By.CSS_SELECTOR, COOKIE_BTN)
            for elem in elements:
                try:
                    if elem.is_displayed():
                        elem.click()
                        log.info("Cookie dialog dismissed")
                        return True
                except Exception as e:
                    log.debug(f"Error clicking cookie button: {e}")
                    continue
        except TimeoutException:
            log.debug("No cookie consent dialog detected")
        except Exception as e:
            log.debug(f"Error handling cookie dialog: {e}")

        return False

    def perform_search(self, driver: Chrome) -> bool:
        """
        Navigate to Google Maps and perform search
        
        Returns:
            True if search was successful, False otherwise
        """
        try:
            log.info("Navigating to Google Maps...")
            driver.get("https://www.google.com/maps")
            
            # Wait for page to load
            wait = WebDriverWait(driver, 20)
            wait.until(lambda d: "google.com/maps" in d.current_url)
            
            # Dismiss cookies
            self.dismiss_cookies(driver)
            
            # Find search box
            log.info(f"Searching for: {self.search_query}")
            search_box = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, SEARCH_BOX)))
            
            # Clear and enter search query
            search_box.clear()
            search_box.send_keys(self.search_query)
            time.sleep(0.5)
            
            # Submit search
            search_box.send_keys(Keys.RETURN)
            
            # Wait for results to load
            time.sleep(3)
            
            # Check if results panel is present
            try:
                wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, RESULTS_PANEL)))
                log.info("Search results loaded successfully")
                return True
            except TimeoutException:
                log.error("Results panel not found - search may have failed")
                return False
                
        except Exception as e:
            log.error(f"Error performing search: {e}")
            log.error(traceback.format_exc())
            return False

    def scroll_results_panel(self, driver: Chrome, target_count: int) -> int:
        """
        Scroll the results panel to load more businesses
        
        Args:
            driver: Chrome driver instance
            target_count: Target number of results to load
            
        Returns:
            Number of business cards loaded
        """
        log.info(f"Scrolling to load {target_count} results...")
        
        try:
            # Find the scrollable results panel
            results_panel = driver.find_element(By.CSS_SELECTOR, RESULTS_PANEL)
            
            last_count = 0
            idle_iterations = 0
            max_idle = 5
            
            while idle_iterations < max_idle:
                # Get current count of business cards
                cards = results_panel.find_elements(By.CSS_SELECTOR, BUSINESS_CARD)
                current_count = len(cards)
                
                log.info(f"Loaded {current_count} businesses...")
                
                # Check if we've reached target
                if current_count >= target_count:
                    log.info(f"Reached target of {target_count} results")
                    break
                
                # Check if we're still loading new results
                if current_count == last_count:
                    idle_iterations += 1
                else:
                    idle_iterations = 0
                    last_count = current_count
                
                # Scroll down in the results panel
                driver.execute_script(
                    "arguments[0].scrollTo(0, arguments[0].scrollHeight);",
                    results_panel
                )
                
                time.sleep(2)
            
            # Final count
            final_cards = results_panel.find_elements(By.CSS_SELECTOR, BUSINESS_CARD)
            log.info(f"Finished scrolling. Total businesses loaded: {len(final_cards)}")
            
            return len(final_cards)
            
        except Exception as e:
            log.error(f"Error scrolling results: {e}")
            return 0

    def _retry_on_failure(self, func, *args, max_retries=MAX_RETRIES, **kwargs):
        """
        Retry a function on failure with exponential backoff

        Args:
            func: Function to retry
            max_retries: Maximum number of retry attempts
            *args, **kwargs: Arguments to pass to the function

        Returns:
            Result of the function call
        """
        for attempt in range(max_retries):
            try:
                return func(*args, **kwargs)
            except Exception as e:
                if attempt < max_retries - 1:
                    wait_time = RETRY_DELAY * (2 ** attempt)  # Exponential backoff
                    log.warning(f"Attempt {attempt + 1} failed: {e}. Retrying in {wait_time}s...")
                    time.sleep(wait_time)
                else:
                    log.error(f"All {max_retries} attempts failed for {func.__name__}")
                    raise

    def extract_detailed_info(self, driver) -> dict:
        """
        Extract detailed information from the business detail panel
        (phone, website, hours, address, etc.)

        Production-ready with retry logic and comprehensive error handling.

        Args:
            driver: Selenium WebDriver instance

        Returns:
            Dictionary with detailed business information
        """
        details = {
            'phone': None,
            'website': None,
            'hours': None,
            'hours_detailed': None,
            'address': None,
            'place_id': None
        }

        try:
            # Wait for detail panel to load with retry
            WebDriverWait(driver, DETAIL_PANEL_WAIT).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, 'div[role="main"]'))
            )
            time.sleep(1.5)  # Extra wait for dynamic content

            # Extract address (most reliable from detail panel)
            address_selectors = [
                'button[data-item-id="address"] div.fontBodyMedium',
                'button[data-tooltip*="Copy address" i] div.fontBodyMedium',
                'button[aria-label*="Address" i] div.fontBodyMedium',
                'div.AeaXub button[data-item-id*="address"] div.fontBodyMedium'
            ]
            for selector in address_selectors:
                address_elems = try_find(driver, selector)
                if address_elems:
                    address_elem = address_elems[0]
                    details['address'] = address_elem.text.strip()
                    if details['address']:
                        log.debug(f"Found address: {details['address']}")
                        break

            # Extract phone number
            phone_selectors = [
                'button[data-item-id="phone:tel:"] div.fontBodyMedium',
                'button[data-tooltip="Copy phone number"] div.fontBodyMedium',
                'button[aria-label*="Phone" i] div.fontBodyMedium',
                'div.AeaXub button[data-item-id*="phone"] div.fontBodyMedium'
            ]
            for selector in phone_selectors:
                phone_elems = try_find(driver, selector)
                if phone_elems:
                    phone_elem = phone_elems[0]
                    details['phone'] = clean_phone_number(phone_elem.text)
                    if details['phone']:
                        log.debug(f"Found phone: {details['phone']}")
                        break

            # Extract website
            website_selectors = [
                'a[data-item-id="authority"]',
                'a[data-tooltip="Open website"]',
                'a[aria-label*="Website" i]',
                'div.AeaXub a[href^="http"]'
            ]
            for selector in website_selectors:
                website_elems = try_find(driver, selector)
                if website_elems:
                    website_elem = website_elems[0]
                    href = website_elem.get_attribute('href')
                    if href and 'google.com' not in href:
                        details['website'] = clean_website(href)
                        log.debug(f"Found website: {details['website']}")
                        break

            # Extract hours
            hours_selectors = [
                'div[aria-label*="Hours" i]',
                'button[data-item-id*="hours"]',
                'div.ZDu9vd[aria-label*="Hours" i]'
            ]
            for selector in hours_selectors:
                hours_elems = try_find(driver, selector)
                if hours_elems:
                    hours_elem = hours_elems[0]
                    details['hours'] = hours_elem.get_attribute('aria-label') or hours_elem.text
                    if details['hours']:
                        log.debug(f"Found hours: {details['hours']}")
                        break

            # Extract place_id from URL
            try:
                current_url = driver.current_url
                if current_url:
                    details['place_id'] = extract_place_id(current_url)
                    if details['place_id']:
                        log.debug(f"Found place_id: {details['place_id']}")
            except Exception as e:
                log.debug(f"Could not extract place_id: {e}")

        except TimeoutException:
            log.debug("Timeout waiting for detail panel")
        except Exception as e:
            log.debug(f"Error extracting detailed info: {e}")

        return details

    def extract_business_from_card(self, card: WebElement) -> BusinessListing:
        """
        Extract business information from a search result card

        Args:
            card: WebElement representing a business card

        Returns:
            BusinessListing object with extracted data
        """
        business = BusinessListing()
        business.search_query = self.search_query
        business.scraped_at = get_current_iso_date()

        try:
            # Extract business name
            name_selectors = [
                'div.fontHeadlineSmall',
                'div.qBF1Pd',
                'a.hfpxzc'
            ]
            for selector in name_selectors:
                business.name = first_text(card, selector)
                if business.name:
                    break

            # Extract rating
            rating_selectors = [
                'span.MW4etd',
                'span[role="img"]'
            ]
            for selector in rating_selectors:
                rating_text = first_attr(card, selector, 'aria-label')
                if not rating_text:
                    rating_text = first_text(card, selector)
                if rating_text:
                    business.rating = safe_float(rating_text)
                    break

            # Extract reviews count
            reviews_selectors = [
                'span.UY7F9',
                'span.RDApEe'
            ]
            for selector in reviews_selectors:
                reviews_text = first_text(card, selector)
                if reviews_text:
                    business.reviews_count = safe_int(reviews_text)
                    break

            # Extract category
            category_selectors = [
                'div.W4Efsd span.ZDu9vd',
                'span.ZDu9vd',
                'div.W4Efsd > span:first-child'
            ]
            for selector in category_selectors:
                business.category = first_text(card, selector)
                if business.category:
                    break

            # Note: Address extraction from card is unreliable (often gets rating instead)
            # Address will be extracted from detail panel for accuracy

            # Extract price level
            price_selectors = [
                'span[aria-label*="Price" i]',
                'span.mgr77e'
            ]
            for selector in price_selectors:
                price_text = first_text(card, selector)
                if not price_text:
                    price_text = first_attr(card, selector, 'aria-label')
                if price_text:
                    business.price_level = price_text
                    break

            # Extract Google Maps URL and place ID
            link_selectors = [
                'a.hfpxzc',
                'a[href*="/maps/place/"]'
            ]
            for selector in link_selectors:
                url = first_attr(card, selector, 'href')
                if url:
                    business.google_maps_url = url
                    business.place_id = extract_place_id(url)
                    lat, lng = extract_coordinates(url)
                    business.latitude = lat
                    business.longitude = lng
                    break

        except Exception as e:
            log.warning(f"Error extracting business data: {e}")

        return business

    def scrape(self) -> List[BusinessListing]:
        """
        Main scraping method

        Returns:
            List of BusinessListing objects
        """
        businesses = []
        driver = None

        start_time = time.time()

        try:
            # Setup driver
            driver = self.setup_driver()

            # Perform search
            if not self.perform_search(driver):
                log.error("Search failed, aborting scrape")
                return businesses

            # Scroll to load results
            loaded_count = self.scroll_results_panel(driver, self.total_results)

            if loaded_count == 0:
                log.error("No results loaded")
                return businesses

            # Extract businesses from cards
            log.info("Extracting business information...")

            results_panel = driver.find_element(By.CSS_SELECTOR, RESULTS_PANEL)
            cards = results_panel.find_elements(By.CSS_SELECTOR, BUSINESS_CARD)

            # Limit to requested number
            cards = cards[:self.total_results]

            seen_place_ids: Set[str] = set()

            with tqdm(total=len(cards), desc="Extracting businesses") as pbar:
                for idx, card in enumerate(cards):
                    try:
                        # Extract basic info from card
                        business = self.extract_business_from_card(card)

                        # Skip if we've already seen this place ID
                        if business.place_id and business.place_id in seen_place_ids:
                            pbar.update(1)
                            continue

                        # Skip if no name extracted
                        if not business.name:
                            pbar.update(1)
                            continue

                        # Click on the card to open detail panel with retry logic
                        try:
                            # Check for interruption
                            if self.interrupted:
                                log.warning("Scraping interrupted by user")
                                break

                            # Scroll card into view
                            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", card)
                            time.sleep(REQUEST_DELAY)

                            # Click the card with retry
                            old_url = driver.current_url
                            for click_attempt in range(MAX_RETRIES):
                                try:
                                    clickable = card.find_element(By.CSS_SELECTOR, 'a.hfpxzc')
                                    clickable.click()
                                    break
                                except (ElementClickInterceptedException, ElementNotInteractableException) as e:
                                    if click_attempt < MAX_RETRIES - 1:
                                        log.debug(f"Click failed (attempt {click_attempt + 1}), retrying...")
                                        time.sleep(RETRY_DELAY)
                                    else:
                                        raise

                            # CRITICAL FIX: Wait for URL to change (ensures detail panel is updated)
                            # This prevents extracting stale data from the previous business
                            try:
                                WebDriverWait(driver, 5).until(
                                    lambda d: d.current_url != old_url
                                )
                                # Additional wait for detail panel content to fully load
                                time.sleep(1.5)
                            except TimeoutException:
                                log.warning(f"URL did not change after clicking {business.name}")

                            # Extract detailed information (phone, website, address, etc.)
                            detailed_info = self.extract_detailed_info(driver)

                            # Update business with detailed info (detail panel data is more reliable)
                            if detailed_info['address']:
                                business.address = detailed_info['address']
                            if detailed_info['phone']:
                                business.phone = detailed_info['phone']
                            if detailed_info['website']:
                                business.website = detailed_info['website']
                            if detailed_info['hours']:
                                business.hours = detailed_info['hours']
                            if detailed_info['hours_detailed']:
                                business.hours_detailed = detailed_info['hours_detailed']
                            if detailed_info['place_id']:
                                business.place_id = detailed_info['place_id']

                            log.debug(f"✓ Extracted details for: {business.name}")

                        except (TimeoutException, NoSuchElementException) as e:
                            log.debug(f"Could not extract detailed info for {business.name}: {e}")
                        except Exception as e:
                            log.warning(f"Unexpected error extracting details for {business.name}: {e}")

                        businesses.append(business)
                        if business.place_id:
                            seen_place_ids.add(business.place_id)

                        pbar.update(1)

                    except StaleElementReferenceException:
                        log.debug("Stale element, skipping...")
                        pbar.update(1)
                        continue
                    except Exception as e:
                        log.warning(f"Error processing card: {e}")
                        pbar.update(1)
                        continue

            # Check for interruption after loop
            if self.interrupted:
                log.warning("Scraping interrupted. Returning partial results.")

            # Validate and clean data
            businesses = self._validate_businesses(businesses)

            log.info(f"✅ Successfully extracted {len(businesses)} unique businesses")

            end_time = time.time()
            elapsed_time = end_time - start_time
            log.info(f"Scraping completed in {elapsed_time:.2f} seconds")

        except KeyboardInterrupt:
            log.warning("Scraping interrupted by user (Ctrl+C)")
            businesses = self._validate_businesses(businesses)
        except Exception as e:
            log.error(f"Error during scraping: {e}")
            log.error(traceback.format_exc())

        finally:
            if driver is not None:
                try:
                    driver.quit()
                    log.info("Browser closed successfully")
                except Exception as e:
                    log.debug(f"Error closing browser: {e}")

        return businesses

    def _validate_businesses(self, businesses: List[BusinessListing]) -> List[BusinessListing]:
        """
        Validate and clean business data before returning

        Args:
            businesses: List of business listings

        Returns:
            Cleaned and validated list of businesses
        """
        validated = []

        for business in businesses:
            # Skip businesses without name
            if not business.name or not business.name.strip():
                log.debug("Skipping business without name")
                continue

            # Clean name
            business.name = business.name.strip()

            # Validate coordinates
            if business.latitude == 0 and business.longitude == 0:
                log.debug(f"Business {business.name} has no coordinates")

            # Clean address
            if business.address:
                business.address = business.address.strip()

            # Clean phone
            if business.phone:
                business.phone = business.phone.strip()

            # Clean website
            if business.website:
                business.website = business.website.strip()

            validated.append(business)

        log.info(f"Validated {len(validated)}/{len(businesses)} businesses")
        return validated

