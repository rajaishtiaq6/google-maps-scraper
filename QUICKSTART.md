# 🚀 Quick Start Guide

Get started with Google Maps Scraper in 5 minutes!

## Step 1: Install Dependencies

```bash
cd google-maps-scraper
pip install -r requirements.txt
```

## Step 2: Run Your First Scrape

```bash
python start.py -s "Coffee shops in New York" -t 10
```

This will:
- Search for "Coffee shops in New York"
- Scrape 10 results
- Save to `result.csv`

## Step 3: View Results

Open `result.csv` in Excel, Google Sheets, or any CSV viewer.

## Common Use Cases

### 1. Restaurant Research
```bash
python start.py -s "Italian restaurants in Chicago" -t 50 -o restaurants.csv
```

### 2. Competitor Analysis
```bash
python start.py -s "Hair salons in Los Angeles" -t 30 -o competitors.csv
```

### 3. Market Research
```bash
python start.py -s "Electronics stores in Tokyo" -t 40 -o market_research.csv
```

### 4. Lead Generation
```bash
python start.py -s "Real estate agents in Miami" -t 100 -o leads.csv
```

### 5. Append New Data
```bash
# First scrape
python start.py -s "Hotels in Paris" -t 50 -o hotels.csv

# Add more later (no duplicates)
python start.py -s "Hotels in Paris France" -t 50 -o hotels.csv --append
```

## Tips for Better Results

### 1. Be Specific with Search Queries
✅ Good: "Turkish restaurants in Toronto Canada"
❌ Bad: "restaurants"

### 2. Use Location Names
✅ Good: "Coffee shops in Manhattan New York"
❌ Bad: "Coffee shops"

### 3. Include Country for International Searches
✅ Good: "Hotels in Paris France"
❌ Bad: "Hotels in Paris" (might give you Paris, Texas!)

### 4. Show Browser Window (if needed)
```bash
python start.py -s "Your query" -t 50 --no-headless
```
**Note:** By default, runs in headless mode (background). Use `--no-headless` to see the browser.

### 5. Use Verbose Mode for Debugging
```bash
python start.py -s "Your query" -t 10 -v
```

## Troubleshooting

### Problem: "No businesses were scraped"
**Solution:** 
- Check your internet connection
- Try running without `-q` flag to see the browser
- Make sure your search query is valid

### Problem: Chrome driver errors
**Solution:**
- Update Google Chrome to the latest version
- The script will auto-download the correct driver

### Problem: Too slow
**Solution:**
- Headless mode is already enabled by default (runs in background)
- Reduce the number of results with `-t`

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Customize settings in `config.yaml`
- Explore the code in `modules/` folder

## Need Help?

- Check the [README.md](README.md) for detailed documentation
- Open an issue on GitHub
- Review the code comments for understanding

---

**Happy Scraping! 🎉**

