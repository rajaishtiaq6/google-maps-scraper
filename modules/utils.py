"""
Utility functions for Google Maps Scraper.
"""
import logging
import re
import time
from datetime import datetime, timezone
from typing import List

from selenium.common.exceptions import (NoSuchElementException,
                                        StaleElementReferenceException,
                                        TimeoutException)
from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Logger
log = logging.getLogger("maps_scraper")


def safe_int(s: str | None) -> int:
    """Safely convert string to integer, returning 0 if not possible"""
    if not s:
        return 0
    m = re.search(r"\d+", s.replace(",", ""))
    return int(m.group()) if m else 0


def safe_float(s: str | None) -> float:
    """Safely convert string to float, returning 0.0 if not possible"""
    if not s:
        return 0.0
    m = re.search(r"[\d\.]+", s.replace(",", "."))
    return float(m.group()) if m else 0.0


def try_find(el: WebElement, css: str, *, all=False) -> List[WebElement]:
    """Safely find elements by CSS selector without raising exceptions"""
    try:
        if all:
            return el.find_elements(By.CSS_SELECTOR, css)
        obj = el.find_element(By.CSS_SELECTOR, css)
        return [obj] if obj else []
    except (NoSuchElementException, StaleElementReferenceException):
        return []


def first_text(el: WebElement, css: str) -> str:
    """Get text from the first matching element that has non-empty text"""
    for e in try_find(el, css, all=True):
        try:
            if (t := e.text.strip()):
                return t
        except StaleElementReferenceException:
            continue
    return ""


def first_attr(el: WebElement, css: str, attr: str) -> str:
    """Get attribute value from the first matching element that has a non-empty value"""
    for e in try_find(el, css, all=True):
        try:
            if (v := (e.get_attribute(attr) or "").strip()):
                return v
        except StaleElementReferenceException:
            continue
    return ""


def click_if(driver: Chrome, css: str, delay: float = .25, timeout: float = 5.0) -> bool:
    """
    Click element if it exists and is clickable, with timeout and better error handling.

    Args:
        driver: WebDriver instance
        css: CSS selector for the element to click
        delay: Time to wait after clicking (seconds)
        timeout: Maximum time to wait for element (seconds)

    Returns:
        True if element was found and clicked, False otherwise
    """
    try:
        # First check if elements exist at all
        elements = driver.find_elements(By.CSS_SELECTOR, css)
        if not elements:
            return False

        # Try clicking the first visible element
        for element in elements:
            try:
                if element.is_displayed() and element.is_enabled():
                    element.click()
                    time.sleep(delay)
                    return True
            except Exception:
                # Try next element if this one fails
                continue

        # If we couldn't click any of the direct elements, try with WebDriverWait
        try:
            WebDriverWait(driver, timeout).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, css))
            ).click()
            time.sleep(delay)
            return True
        except TimeoutException:
            return False

    except Exception as e:
        log.debug(f"Error in click_if: {str(e)}")
        return False


def get_current_iso_date() -> str:
    """Get current date in ISO format"""
    return datetime.now(timezone.utc).isoformat()


def extract_place_id(url: str) -> str:
    """Extract place ID from Google Maps URL"""
    # Pattern: /place/.../@lat,lng,zoom/data=!4m...!1s<PLACE_ID>
    # or ChIJ... pattern
    patterns = [
        r'!1s(ChIJ[a-zA-Z0-9_-]+)',
        r'place/(ChIJ[a-zA-Z0-9_-]+)',
        r'cid=(\d+)'
    ]
    
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    
    return ""


def extract_coordinates(url: str) -> tuple:
    """Extract latitude and longitude from Google Maps URL"""
    # Try multiple patterns

    # Pattern 1: !3d<lat>!4d<lng> (most common in data URLs)
    pattern1 = r'!3d(-?\d+\.?\d*)!4d(-?\d+\.?\d*)'
    match = re.search(pattern1, url)
    if match:
        return float(match.group(1)), float(match.group(2))

    # Pattern 2: @lat,lng,zoom (standard format)
    pattern2 = r'@(-?\d+\.\d+),(-?\d+\.\d+)'
    match = re.search(pattern2, url)
    if match:
        return float(match.group(1)), float(match.group(2))

    # Pattern 3: ll=lat,lng (alternative format)
    pattern3 = r'll=(-?\d+\.\d+),(-?\d+\.\d+)'
    match = re.search(pattern3, url)
    if match:
        return float(match.group(1)), float(match.group(2))

    return 0.0, 0.0


def clean_phone_number(phone: str) -> str:
    """Clean and format phone number"""
    if not phone:
        return ""
    # Remove common prefixes and clean
    phone = phone.replace("Phone:", "").replace("Tel:", "").strip()
    return phone


def clean_website(website: str) -> str:
    """Clean and format website URL"""
    if not website:
        return ""
    # Remove tracking parameters if needed
    website = website.strip()
    return website

