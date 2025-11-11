# 🗺️ Google Maps Business Scraper

![Python](https://img.shields.io/badge/Python-3.10%20%7C%203.11%20%7C%203.12%20%7C%203.13-blue)
![License](https://img.shields.io/badge/License-MIT-yellow)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

A powerful and easy-to-use Python scraper for extracting business listings from Google Maps search results. Built with Selenium and undetected-chromedriver to reliably scrape business information including names, addresses, ratings, reviews, and more.

## ✨ Features

- 🔍 **Search-based scraping**: Search for any type of business in any location
- 📊 **Comprehensive data extraction**: Name, address, phone, website, ratings, reviews count, category, and more
- 💾 **CSV export**: Clean, structured CSV output with all business details
- 🔄 **Append mode**: Add new results to existing CSV files without duplicates
- 👻 **Stealth mode**: Uses undetected-chromedriver to avoid detection
- 🎯 **Customizable**: Control number of results, output file, and more
- 🚀 **Fast & efficient**: Optimized scrolling and data extraction
- 📝 **Detailed logging**: Track scraping progress with comprehensive logs

## 📋 Requirements

- Python 3.10 or higher
- Google Chrome browser (latest version recommended)
- Internet connection

## 🚀 Installation

1. **Clone or download this project**

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Verify installation:**
```bash
python start.py --help
```

## 💻 Usage

### Basic Usage

Search for businesses and save to CSV:

```bash
python start.py -s "Turkish Restaurants in Toronto Canada" -t 20
```

### Command-Line Arguments

| Argument | Short | Description | Default |
|----------|-------|-------------|---------|
| `--search` | `-s` | Search query for Google Maps | "turkish stores in toronto Canada" |
| `--total` | `-t` | Number of results to scrape | 1 |
| `--output` | `-o` | Output CSV file path | result.csv |
| `--append` | | Append to existing file instead of overwriting | Off |
| `--headless` | `-q` | Run browser in headless mode (no window) | **On** |
| `--no-headless` | | Show browser window (disable headless) | Off |
| `--verbose` | `-v` | Enable verbose logging | Off |

### Examples

**1. Search for coffee shops in New York (50 results):**
```bash
python start.py -s "Coffee shops in New York" -t 50 -o coffee_shops.csv
```

**2. Search for hotels in Paris and append to existing file:**
```bash
python start.py -s "Hotels in Paris" -t 30 -o hotels.csv --append
```

**3. Search for gyms in London (show browser window):**
```bash
python start.py -s "Gyms in London" -t 15 --no-headless
```

**Note:** By default, browser runs in **headless mode** (background). Use `--no-headless` to see the browser.

**4. Search with verbose logging:**
```bash
python start.py -s "Pizza restaurants in Chicago" -t 25 -v
```

**5. Search for specific business types:**
```bash
# Restaurants
python start.py -s "Italian restaurants in Rome Italy" -t 40

# Stores
python start.py -s "Electronics stores in Tokyo Japan" -t 30

# Services
python start.py -s "Hair salons in Los Angeles" -t 20

# Tourist attractions
python start.py -s "Museums in Paris France" -t 15
```

## 📊 Output Format

The scraper generates a CSV file with the following columns:

| Column | Description |
|--------|-------------|
| `name` | Business name |
| `place_id` | Google Maps place ID (unique identifier) |
| `google_maps_url` | Full Google Maps URL |
| `address` | Business address |
| `phone` | Phone number |
| `website` | Business website |
| `rating` | Average rating (0-5) |
| `reviews_count` | Total number of reviews |
| `category` | Business category/type |
| `price_level` | Price level (e.g., $$, $$$) |
| `latitude` | Latitude coordinate |
| `longitude` | Longitude coordinate |
| `hours` | Opening hours |
| `hours_detailed` | Detailed hours by day |
| `photos` | Photo URLs (comma-separated) |
| `attributes` | Additional attributes (JSON format) |
| `search_query` | Original search query used |
| `scraped_at` | Timestamp when scraped (ISO format) |

### Sample Output

```csv
name,address,phone,website,rating,reviews_count,category,price_level,latitude,longitude
"Turkish Delight Restaurant","123 Main St, Toronto, ON","(416) 555-1234","https://example.com",4.5,234,"Turkish Restaurant","$$",43.6532,-79.3832
"Istanbul Grill","456 Queen St, Toronto, ON","(416) 555-5678","https://istanbulgrill.com",4.7,456,"Turkish Restaurant","$$$",43.6542,-79.3842
```

## 🛠️ Configuration

You can also use the `config.yaml` file for default settings:

```yaml
# Default search settings
search_query: "turkish stores in toronto Canada"
total_results: 20

# Output settings
output_file: "result.csv"
append_mode: false

# Browser settings
headless: true

# Logging
verbose: false
```

## 📁 Project Structure

```
google-maps-scraper/
├── start.py                # Main entry point
├── requirements.txt        # Python dependencies
├── config.yaml            # Configuration file
├── README.md              # This file
├── .gitignore            # Git ignore rules
└── modules/
    ├── __init__.py       # Package initializer
    ├── cli.py            # Command-line interface
    ├── models.py         # Data models
    ├── maps_scraper.py   # Core scraping logic
    ├── csv_storage.py    # CSV export handler
    └── utils.py          # Utility functions
```

## 🔧 Troubleshooting

### Chrome driver issues
If you encounter Chrome driver errors:
- Make sure Google Chrome is installed and up to date
- The script will automatically download the correct ChromeDriver version

### No results found
If scraping returns no results:
- Check your search query is valid
- Try running without headless mode to see what's happening: remove `-q` flag
- Increase wait times if you have a slow internet connection

### Rate limiting
If Google blocks your requests:
- Add delays between requests
- Use a VPN or proxy
- Run in non-headless mode

## ⚠️ Legal Disclaimer

This tool is for educational purposes only. When using this scraper:

- ✅ Respect Google's Terms of Service
- ✅ Don't overload Google's servers with too many requests
- ✅ Use reasonable delays between requests
- ✅ Only scrape publicly available data
- ❌ Don't use for commercial purposes without proper authorization
- ❌ Don't scrape personal or sensitive information

**Use responsibly and ethically!**

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests

## 🙏 Acknowledgments

- Built with [Selenium](https://www.selenium.dev/)
- Uses [undetected-chromedriver](https://github.com/ultrafunkamsterdam/undetected-chromedriver)
- Inspired by the Google Reviews Scraper project

## 📧 Support

If you encounter any issues or have questions, please open an issue on GitHub.

---

**Happy Scraping! 🚀**

