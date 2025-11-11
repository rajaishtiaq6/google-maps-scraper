"""
Command-line interface for Google Maps Scraper.
"""
import argparse


def parse_arguments():
    """Parse command line arguments"""
    parser = argparse.ArgumentParser(
        description="Google Maps Business Scraper - Extract business listings from Google Maps",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python start.py -s "Turkish Restaurants in Toronto Canada" -t 20
  python start.py -s "Coffee shops in New York" -t 50 -o coffee_shops.csv
  python start.py -s "Hotels in Paris" -t 30 -o hotels.csv --append
  python start.py -s "Gyms in London" -t 15 --no-headless  # Show browser window
        """
    )
    
    # Required arguments
    parser.add_argument(
        "-s", "--search",
        type=str,
        default="turkish stores in toronto Canada",
        help="Search query for Google Maps (default: 'turkish stores in toronto Canada')"
    )
    
    parser.add_argument(
        "-t", "--total",
        type=int,
        default=1,
        help="Number of results to scrape (default: 1)"
    )
    
    # Optional arguments
    parser.add_argument(
        "-o", "--output",
        type=str,
        default="result.csv",
        help="Output CSV file path (default: result.csv)"
    )
    
    parser.add_argument(
        "--append",
        action="store_true",
        help="Append results to the output file instead of overwriting (default: off)"
    )
    
    parser.add_argument(
        "-q", "--headless",
        action="store_true",
        default=True,
        help="Run Chrome in headless mode (default: on, use --no-headless to show browser)"
    )

    parser.add_argument(
        "--no-headless",
        action="store_false",
        dest="headless",
        help="Show browser window (disable headless mode)"
    )
    
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Enable verbose logging (DEBUG level)"
    )
    
    args = parser.parse_args()
    
    return args

