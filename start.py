#!/usr/bin/env python3
"""
Google Maps Business Scraper
============================

Main entry point for the scraper.

Usage:
    python start.py -s "Turkish Restaurants in Toronto Canada" -t 20
    python start.py -s "Coffee shops in New York" -t 50 -o coffee_shops.csv
    python start.py -s "Hotels in Paris" -t 30 -o hotels.csv --append
"""

import logging
import sys
from datetime import datetime
from pathlib import Path
from logging.handlers import RotatingFileHandler

from modules.cli import parse_arguments
from modules.maps_scraper import GoogleMapsScraper
from modules.csv_storage import CSVStorage


def setup_logging(verbose: bool = False):
    """
    Setup production-ready logging configuration with file and console output

    Args:
        verbose: Enable debug logging
    """
    log_level = logging.DEBUG if verbose else logging.INFO

    # Create logs directory
    log_dir = Path("logs")
    log_dir.mkdir(exist_ok=True)

    # Create formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )

    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(log_level)
    console_handler.setFormatter(formatter)

    # File handler with rotation (10MB max, keep 5 backups)
    log_file = log_dir / f"scraper_{datetime.now().strftime('%Y%m%d')}.log"
    file_handler = RotatingFileHandler(
        log_file,
        maxBytes=10 * 1024 * 1024,  # 10MB
        backupCount=5,
        encoding='utf-8'
    )
    file_handler.setLevel(logging.DEBUG)  # Always log debug to file
    file_handler.setFormatter(formatter)

    # Error file handler (errors only)
    error_file = log_dir / f"errors_{datetime.now().strftime('%Y%m%d')}.log"
    error_handler = RotatingFileHandler(
        error_file,
        maxBytes=10 * 1024 * 1024,
        backupCount=5,
        encoding='utf-8'
    )
    error_handler.setLevel(logging.ERROR)
    error_handler.setFormatter(formatter)

    # Configure root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.DEBUG)
    root_logger.addHandler(console_handler)
    root_logger.addHandler(file_handler)
    root_logger.addHandler(error_handler)

    # Configure scraper logger
    scraper_logger = logging.getLogger("maps_scraper")
    scraper_logger.setLevel(log_level)

    # Log startup info
    scraper_logger.info(f"Logging initialized - Console: {log_level}, File: DEBUG")
    scraper_logger.info(f"Log file: {log_file}")
    scraper_logger.info(f"Error log: {error_file}")


def main():
    """
    Main function to initialize and run the scraper
    Production-ready with comprehensive error handling
    """
    log = None

    try:
        # Parse command line arguments
        args = parse_arguments()

        # Setup logging
        setup_logging(args.verbose)

        log = logging.getLogger("maps_scraper")

        # Display configuration
        log.info("=" * 60)
        log.info("🗺️  Google Maps Business Scraper - Production Ready")
        log.info("=" * 60)
        log.info(f"Search Query: {args.search}")
        log.info(f"Target Results: {args.total}")
        log.info(f"Output File: {args.output}")
        log.info(f"Mode: {'Append' if args.append else 'Overwrite'}")
        log.info(f"Headless: {args.headless}")
        log.info("=" * 60)

        # Validate inputs
        if not args.search or not args.search.strip():
            log.error("Search query cannot be empty!")
            sys.exit(1)

        if args.total <= 0:
            log.error("Total results must be greater than 0!")
            sys.exit(1)

        # Initialize CSV storage
        csv_storage = CSVStorage(output_file=args.output, append_mode=args.append)

        # Show existing file info if in append mode
        if args.append:
            file_info = csv_storage.get_file_info()
            if file_info['exists']:
                log.info(f"Existing file has {file_info['row_count']} rows")
                existing_ids = csv_storage.load_existing_place_ids()
                log.info(f"Loaded {len(existing_ids)} existing place IDs to avoid duplicates")

        # Initialize scraper
        scraper = GoogleMapsScraper(
            search_query=args.search,
            total_results=args.total,
            headless=args.headless
        )

        # Run scraper
        log.info("🚀 Starting scraper...")
        start_time = datetime.now()

        businesses = scraper.scrape()

        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()

        # Check if we got any results
        if not businesses:
            log.warning("⚠️  No businesses were scraped!")
            log.info("This could be due to:")
            log.info("  - No search results found for your query")
            log.info("  - Google Maps page structure has changed")
            log.info("  - Network issues or timeouts")
            log.info("  - Bot detection (try increasing delays)")
            return

        # Save to CSV
        log.info(f"💾 Saving {len(businesses)} businesses to CSV...")
        success = csv_storage.save_businesses(businesses)

        if success:
            log.info("=" * 60)
            log.info("✅ Scraping completed successfully!")
            log.info(f"📊 Total businesses scraped: {len(businesses)}")
            log.info(f"⏱️  Duration: {duration:.2f} seconds")
            log.info(f"⚡ Speed: {len(businesses)/duration:.2f} businesses/second")
            log.info(f"📁 Output file: {args.output}")

            # Show file info
            file_info = csv_storage.get_file_info()
            log.info(f"📈 Total rows in file: {file_info['row_count']}")
            log.info(f"💾 File size: {file_info['size']:,} bytes")
            log.info("=" * 60)
        else:
            log.error("❌ Failed to save results to CSV")
            sys.exit(1)

    except KeyboardInterrupt:
        if log:
            log.warning("\n⚠️  Scraping interrupted by user (Ctrl+C)")
            log.info("Partial results may have been saved")
        sys.exit(0)

    except Exception as e:
        if log:
            log.error(f"❌ Fatal error: {e}")
            log.error("Check logs/errors_*.log for details")
        else:
            print(f"Fatal error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

