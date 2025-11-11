# 🗺️ Google Maps Business Scraper

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Production%20Ready-brightgreen)

A powerful, production-ready Python scraper for extracting business listings from Google Maps. Built with Selenium and undetected-chromedriver for reliable data extraction with stealth capabilities.

## 📖 Overview

This tool allows you to search for any type of business on Google Maps and extract comprehensive information including business names, addresses, phone numbers, websites, ratings, reviews, coordinates, and more. Perfect for market research, lead generation, competitor analysis, and data collection.

## ✨ Key Features

- 🔍 **Flexible Search** - Search any business type in any location
- 📊 **Rich Data Extraction** - 16+ data fields including contact info, ratings, coordinates, hours, and photos
- 💾 **CSV Export** - Clean, structured output ready for analysis
- 🔄 **Append Mode** - Add new results to existing files without duplicates
- 👻 **Stealth Mode** - Undetected ChromeDriver to avoid bot detection
- 🛡️ **Production Ready** - Retry logic, error handling, graceful shutdown, and automatic backups
- 📝 **Comprehensive Logging** - Rotating file logs with multiple verbosity levels
- ⚡ **Optimized Performance** - Efficient scrolling and data extraction algorithms

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- Google Chrome browser (latest version)
- Internet connection

### Installation

1. **Clone the repository:**
```bash
git clone https://github.com/rajaishtiaq6/google-maps-scraper.git
cd google-maps-scraper
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Verify installation:**
```bash
python start.py --help
```

### Basic Usage

```bash
python start.py -s "Coffee shops in New York" -t 50
```

This will scrape 50 coffee shops in New York and save the results to `result.csv`.

## 💻 Usage

### Command-Line Arguments

| Argument | Short | Description | Default |
|----------|-------|-------------|---------|
| `--search` | `-s` | Search query (e.g., "Coffee shops in NYC") | Required |
| `--total` | `-t` | Number of results to scrape | 20 |
| `--output` | `-o` | Output CSV file path | `result.csv` |
| `--append` | | Append to existing file (no duplicates) | Off |
| `--headless` | `-q` | Run browser in headless mode | **On** (default) |
| `--no-headless` | | Show browser window | Off |
| `--verbose` | `-v` | Enable verbose logging | Off |

### Usage Examples

**Basic search:**
```bash
python start.py -s "Italian restaurants in Chicago" -t 50
```

**Custom output file:**
```bash
python start.py -s "Hotels in Paris" -t 100 -o hotels.csv
```

**Append to existing file:**
```bash
python start.py -s "Coffee shops in Seattle" -t 30 -o cafes.csv --append
```

**Show browser window (debugging):**
```bash
python start.py -s "Gyms in London" -t 20 --no-headless
```

**Verbose logging:**
```bash
python start.py -s "Real estate agents in Miami" -t 50 -v
```

**Multiple searches (append mode):**
```bash
python start.py -s "Sushi restaurants in NYC" -t 30 -o restaurants.csv
python start.py -s "Pizza restaurants in NYC" -t 30 -o restaurants.csv --append
python start.py -s "Thai restaurants in NYC" -t 30 -o restaurants.csv --append
```

## 🛠️ Configuration

### Using config.yaml

You can set default values in `config.yaml`:

```yaml
# Search settings
search_query: "Coffee shops in New York"
total_results: 50

# Output settings
output_file: "result.csv"
append_mode: false

# Browser settings
headless: true

# Logging
verbose: false
```

Command-line arguments override config file settings.

## 📊 Output Data

### Extracted Fields

The scraper extracts 16+ data fields for each business:

| Field | Description |
|-------|-------------|
| `name` | Business name |
| `place_id` | Unique Google Maps identifier |
| `google_maps_url` | Direct link to Google Maps listing |
| `address` | Full street address |
| `phone` | Contact phone number |
| `website` | Business website URL |
| `rating` | Average rating (0-5 stars) |
| `reviews_count` | Total number of reviews |
| `category` | Business type/category |
| `price_level` | Price range (e.g., $, $$, $$$) |
| `latitude` | GPS latitude coordinate |
| `longitude` | GPS longitude coordinate |
| `hours` | Opening hours summary |
| `hours_detailed` | Detailed hours by day of week |
| `photos` | Photo URLs (comma-separated) |
| `attributes` | Additional attributes (JSON) |
| `search_query` | Original search query |
| `scraped_at` | Timestamp (ISO 8601 format) |

### Output Format

Results are saved as CSV files, ready to import into Excel, Google Sheets, or any data analysis tool.

**Sample output:**
```csv
name,address,phone,website,rating,reviews_count,category,latitude,longitude
"Blue Bottle Coffee","123 5th Ave, New York, NY","(212) 555-0100","https://bluebottlecoffee.com",4.5,1250,"Coffee Shop",40.7589,-73.9851
"Stumptown Coffee","456 Broadway, New York, NY","(212) 555-0200","https://stumptowncoffee.com",4.7,890,"Coffee Shop",40.7614,-73.9776
```

## 📁 Project Structure

```
google-maps-scraper/
├── start.py              # Main entry point
├── requirements.txt      # Python dependencies
├── config.yaml          # Configuration file
├── LICENSE              # MIT License
├── README.md            # Documentation
├── .gitignore          # Git ignore rules
└── modules/
    ├── __init__.py     # Package initializer
    ├── cli.py          # Command-line argument parser
    ├── models.py       # Data models (BusinessListing)
    ├── maps_scraper.py # Core scraping engine
    ├── csv_storage.py  # CSV export handler
    └── utils.py        # Utility functions
```

## 🔧 Troubleshooting

### Common Issues

**ChromeDriver errors:**
- Ensure Google Chrome is installed and updated
- The script auto-downloads the correct ChromeDriver version
- Try running with `--no-headless` to see browser activity

**No results found:**
- Verify your search query is specific (e.g., "Coffee shops in New York, NY")
- Check your internet connection
- Try with `--no-headless` to debug visually
- Use `-v` flag for verbose logging

**Rate limiting / Blocked requests:**
- Google may temporarily block excessive requests
- Add delays between runs
- Reduce the number of results per request
- Consider using a VPN or proxy

**Memory issues:**
- Process large datasets in batches using append mode
- Close other applications to free up RAM

### Getting Help

- Check the logs in the `logs/` directory for detailed error information
- Run with `-v` flag for verbose output
- Open an issue on GitHub with error details

## 🎯 Use Cases

- **Market Research** - Analyze competitors and market trends
- **Lead Generation** - Build prospect lists for sales outreach
- **Data Analysis** - Collect data for business intelligence
- **Location Intelligence** - Map business distributions and demographics
- **Competitor Analysis** - Track competitor locations and ratings
- **Academic Research** - Gather data for research projects

## ⚠️ Legal & Ethical Use

**Important:** This tool is for educational and research purposes only.

### Guidelines

✅ **Do:**
- Respect Google's Terms of Service
- Use reasonable request rates and delays
- Only scrape publicly available information
- Use data responsibly and ethically
- Comply with data protection regulations (GDPR, CCPA, etc.)

❌ **Don't:**
- Overload Google's servers with excessive requests
- Use for unauthorized commercial purposes
- Scrape personal or sensitive information
- Violate privacy laws or regulations
- Resell or redistribute scraped data without permission

**Disclaimer:** Users are solely responsible for ensuring their use complies with all applicable laws and terms of service. The authors assume no liability for misuse.

## 📝 License

This project is licensed under the **MIT License**.

```
MIT License

Copyright (c) 2025 Google Maps Scraper

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

See the [LICENSE](LICENSE) file for full details.

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

- 🐛 **Report bugs** - Open an issue with details and steps to reproduce
- 💡 **Suggest features** - Share ideas for improvements
- 🔧 **Submit pull requests** - Fix bugs or add new features
- 📖 **Improve documentation** - Help make the docs clearer

## 🙏 Acknowledgments

Built with these excellent open-source projects:

- [Selenium WebDriver](https://www.selenium.dev/) - Browser automation framework
- [undetected-chromedriver](https://github.com/ultrafunkamsterdam/undetected-chromedriver) - Stealth ChromeDriver
- [tqdm](https://github.com/tqdm/tqdm) - Progress bars
- [PyYAML](https://pyyaml.org/) - YAML configuration parser

## 📧 Support

- **Issues:** [GitHub Issues](https://github.com/yourusername/google-maps-scraper/issues)
- **Discussions:** [GitHub Discussions](https://github.com/yourusername/google-maps-scraper/discussions)

---

**Made with ❤️ for the open-source community**

