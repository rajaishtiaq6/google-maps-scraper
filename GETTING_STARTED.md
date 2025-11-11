# 🚀 Getting Started with Google Maps Scraper

Welcome! This guide will help you get up and running with the Google Maps Scraper in just a few minutes.

## 📦 What You Need

Before starting, make sure you have:
- ✅ Python 3.10 or higher installed
- ✅ Google Chrome browser installed
- ✅ Internet connection

## 🔧 Step-by-Step Setup

### Step 1: Navigate to the Project Folder

```bash
cd google-maps-scraper
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- `selenium` - For browser automation
- `undetected-chromedriver` - To avoid detection
- `tqdm` - For progress bars
- `python-dateutil` - For date handling

**Installation time:** ~1-2 minutes

### Step 3: Test Your Installation

```bash
python test_installation.py
```

This will verify:
- ✅ Python version is correct
- ✅ All dependencies are installed
- ✅ Chrome browser is available
- ✅ Project files are in place

If all tests pass, you're ready to go! 🎉

## 🎯 Your First Scrape

Let's scrape 5 coffee shops in New York:

```bash
python start.py -s "Coffee shops in New York" -t 5
```

**What happens:**
1. Chrome browser runs in background (headless mode - you won't see it)
2. Navigates to Google Maps
3. Searches for "Coffee shops in New York"
4. Scrolls through results
5. Extracts business information
6. Saves to `result.csv`
7. Browser closes

**Note:** To see the browser window, add `--no-headless` flag

**Time:** ~30-60 seconds for 5 results

## 📊 View Your Results

Open `result.csv` in:
- Microsoft Excel
- Google Sheets
- Any text editor
- LibreOffice Calc

You'll see columns like:
- Business name
- Address
- Phone number
- Website
- Rating
- Reviews count
- And more!

## 🎓 Learn the Commands

### Basic Syntax

```bash
python start.py -s "SEARCH QUERY" -t NUMBER_OF_RESULTS
```

### Common Examples

**1. Restaurants:**
```bash
python start.py -s "Italian restaurants in Chicago" -t 20
```

**2. Hotels:**
```bash
python start.py -s "Hotels in Paris France" -t 30
```

**3. Stores:**
```bash
python start.py -s "Electronics stores in Tokyo" -t 15
```

**4. Services:**
```bash
python start.py -s "Hair salons in Los Angeles" -t 25
```

## 🔥 Advanced Features

### 1. Custom Output File

Save to a specific file:
```bash
python start.py -s "Pizza places in NYC" -t 20 -o pizza_nyc.csv
```

### 2. Append Mode

Add more results to an existing file (no duplicates):
```bash
# First scrape
python start.py -s "Gyms in London" -t 20 -o gyms.csv

# Add more later
python start.py -s "Fitness centers in London" -t 20 -o gyms.csv --append
```

### 3. Show Browser Window (Optional)

By default, the browser runs in **headless mode** (background, no window).
To see the browser window:
```bash
python start.py -s "Coffee shops in Seattle" -t 30 --no-headless
```

**Note:** Headless mode (default) is faster and uses less resources.

### 4. Verbose Logging

See detailed debug information:
```bash
python start.py -s "Restaurants in Miami" -t 10 -v
```

**Useful for:**
- Troubleshooting
- Understanding what's happening
- Debugging issues

## 💡 Pro Tips

### Tip 1: Be Specific with Locations
✅ **Good:** "Turkish restaurants in Toronto Canada"
❌ **Bad:** "Turkish restaurants"

### Tip 2: Include Country for International Searches
✅ **Good:** "Hotels in Paris France"
❌ **Bad:** "Hotels in Paris" (might give Paris, Texas!)

### Tip 3: Headless Mode is Default (Faster)
Headless mode is already enabled by default for faster scraping.
Use `--no-headless` only if you need to see the browser.

### Tip 4: Start Small, Then Scale
```bash
# Test with 5 results first
python start.py -s "Test query" -t 5

# If it works, scale up
python start.py -s "Test query" -t 50 -q
```

### Tip 5: Use Append Mode for Multiple Searches
```bash
python start.py -s "Sushi in NYC" -t 30 -o restaurants.csv
python start.py -s "Pizza in NYC" -t 30 -o restaurants.csv --append
python start.py -s "Burgers in NYC" -t 30 -o restaurants.csv --append
```

## 🎯 Common Use Cases

### Use Case 1: Market Research
```bash
# Research competitors in your area
python start.py -s "Coffee shops in your city" -t 50 -o competitors.csv
```

### Use Case 2: Lead Generation
```bash
# Find potential clients
python start.py -s "Real estate agents in Miami" -t 100 -o leads.csv
```

### Use Case 3: Data Analysis
```bash
# Collect data for analysis
python start.py -s "Restaurants in Chicago" -t 200 -o data.csv -q
```

### Use Case 4: Location Intelligence
```bash
# Map business distributions
python start.py -s "Pharmacies in London" -t 100 -o pharmacies.csv
```

## 🐛 Troubleshooting

### Problem: "No businesses were scraped"

**Solutions:**
1. Check your internet connection
2. Verify your search query is valid
3. Try running without `-q` to see the browser
4. Make sure Chrome is up to date

### Problem: Chrome driver errors

**Solutions:**
1. Update Google Chrome to the latest version
2. Restart your computer
3. Reinstall dependencies: `pip install -r requirements.txt --force-reinstall`

### Problem: Scraping is slow

**Solutions:**
1. Headless mode is already enabled by default (runs in background)
2. Reduce number of results
3. Check your internet speed
4. Close other applications

### Problem: Getting blocked by Google

**Solutions:**
1. Add delays between scrapes
2. Don't scrape too many results at once
3. Use a VPN if necessary
4. Try showing browser window with `--no-headless`

## 📚 Next Steps

1. ✅ Read the [README.md](README.md) for complete documentation
2. ✅ Check [QUICKSTART.md](QUICKSTART.md) for quick reference
3. ✅ Explore [examples.py](examples.py) for code examples
4. ✅ Review [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) for technical details

## 🎓 Learning Resources

### Understand the Code
- `start.py` - Start here to see the flow
- `modules/maps_scraper.py` - Core scraping logic
- `modules/models.py` - Data structure
- `examples.py` - Usage examples

### Customize the Scraper
- Modify CSS selectors in `maps_scraper.py`
- Add new fields in `models.py`
- Change export format in `csv_storage.py`

## ⚠️ Important Notes

### Legal & Ethical Use
- ✅ Use for research and analysis
- ✅ Respect rate limits
- ✅ Only scrape public data
- ❌ Don't overload Google's servers
- ❌ Don't use for spam or harassment

### Best Practices
- Start with small test runs
- Use headless mode for production
- Save results regularly
- Keep Chrome updated
- Monitor for errors

## 🆘 Need Help?

1. **Check the documentation:**
   - README.md
   - QUICKSTART.md
   - PROJECT_SUMMARY.md

2. **Run tests:**
   ```bash
   python test_installation.py
   ```

3. **Enable verbose mode:**
   ```bash
   python start.py -s "Your query" -t 5 -v
   ```

4. **Check examples:**
   ```bash
   python examples.py
   ```

## 🎉 You're Ready!

You now know everything you need to start scraping Google Maps!

**Quick command to remember:**
```bash
python start.py -s "WHAT YOU WANT" -t HOW_MANY
```

**Happy Scraping! 🚀**

---

*Last Updated: November 2025*

