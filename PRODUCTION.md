# 🚀 Production Deployment Guide

## Production-Ready Features

### ✅ **Implemented Features**

1. **Error Handling & Recovery**
   - Retry logic with exponential backoff
   - Graceful degradation on failures
   - Comprehensive exception handling
   - Stale element recovery

2. **Rate Limiting & Delays**
   - Request delays between operations
   - Scroll pause times
   - Configurable retry delays
   - Prevents detection and blocking

3. **Signal Handling**
   - Graceful shutdown on SIGINT/SIGTERM
   - Cleanup on interruption
   - Partial results saved on Ctrl+C

4. **Data Validation**
   - Input validation
   - Output data cleaning
   - Duplicate detection
   - Empty data filtering

5. **Logging & Monitoring**
   - Structured logging
   - Debug/Info/Warning/Error levels
   - File and console output
   - Progress tracking with tqdm

6. **Memory Optimization**
   - Efficient data structures
   - Resource cleanup
   - Browser session management

7. **Backup & Safety**
   - Automatic CSV backups
   - Append mode support
   - Duplicate prevention

---

## Configuration

### Environment Variables

```bash
# Optional: Chrome binary location (for containers)
export CHROME_BIN=/usr/bin/google-chrome

# Optional: ChromeDriver path (for containers)
export CHROMEDRIVER_PATH=/usr/bin/chromedriver
```

### Production Settings

Edit `config.yaml` for production:

```yaml
# Production configuration
headless: true              # Always true in production
max_results: 100           # Adjust based on needs
output_file: "data/results.csv"
append_mode: false
verbose: false             # Set to false in production
```

---

## Deployment Options

### 1. **Local Server**

```bash
# Install dependencies
pip install -r requirements.txt

# Run scraper
python start.py -s "Coffee shops in New York" -t 100 -o results.csv
```

### 2. **Docker Container**

```dockerfile
FROM python:3.10-slim

# Install Chrome and ChromeDriver
RUN apt-get update && apt-get install -y \
    wget \
    gnupg \
    unzip \
    && wget -q -O - https://dl-ssl.google.com/linux/linux_signing_key.pub | apt-key add - \
    && echo "deb http://dl.google.com/linux/chrome/deb/ stable main" >> /etc/apt/sources.list.d/google.list \
    && apt-get update \
    && apt-get install -y google-chrome-stable \
    && rm -rf /var/lib/apt/lists/*

# Set environment variables
ENV CHROME_BIN=/usr/bin/google-chrome
ENV CHROMEDRIVER_PATH=/usr/bin/chromedriver

# Copy application
WORKDIR /app
COPY . /app

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Run scraper
CMD ["python", "start.py"]
```

### 3. **Cron Job**

```bash
# Edit crontab
crontab -e

# Run daily at 2 AM
0 2 * * * cd /path/to/google-maps-scraper && python start.py -s "Your Query" -t 100 -a >> /var/log/maps-scraper.log 2>&1
```

### 4. **Systemd Service**

Create `/etc/systemd/system/maps-scraper.service`:

```ini
[Unit]
Description=Google Maps Scraper
After=network.target

[Service]
Type=oneshot
User=scraper
WorkingDirectory=/opt/google-maps-scraper
ExecStart=/usr/bin/python3 start.py -s "Your Query" -t 100
StandardOutput=append:/var/log/maps-scraper.log
StandardError=append:/var/log/maps-scraper-error.log

[Install]
WantedBy=multi-user.target
```

Enable and start:

```bash
sudo systemctl enable maps-scraper.service
sudo systemctl start maps-scraper.service
```

---

## Monitoring & Logging

### Log Files

```bash
# View logs
tail -f logs/scraper.log

# Search for errors
grep "ERROR" logs/scraper.log

# Monitor progress
grep "Successfully extracted" logs/scraper.log
```

### Health Checks

```bash
# Check if process is running
ps aux | grep start.py

# Check output file
ls -lh result.csv

# Validate CSV
python -c "import csv; print(sum(1 for _ in csv.reader(open('result.csv'))))"
```

---

## Performance Tuning

### Recommended Settings

| Use Case | Results | Headless | Delay |
|----------|---------|----------|-------|
| Development | 10-20 | No | 1s |
| Testing | 50-100 | Yes | 1s |
| Production | 100-500 | Yes | 2s |
| Bulk Scraping | 500+ | Yes | 3s |

### Optimization Tips

1. **Use headless mode** in production (faster, less resources)
2. **Increase delays** if getting blocked
3. **Batch processing** for large datasets
4. **Monitor memory** usage for long runs
5. **Use append mode** for incremental updates

---

## Error Handling

### Common Issues

**1. Browser Detection**
```bash
# Solution: Increase delays
python start.py -s "query" -t 100 --delay 3
```

**2. Memory Issues**
```bash
# Solution: Process in batches
python start.py -s "query" -t 100 -a  # Append mode
```

**3. Network Timeouts**
```bash
# Solution: Retry with longer timeout
# Edit MAX_RETRIES and RETRY_DELAY in maps_scraper.py
```

**4. Permission Denied**
```bash
# Solution: Check file permissions
chmod 644 result.csv
```

---

## Security Best Practices

1. **Rate Limiting**: Don't scrape too aggressively
2. **User Agent**: Uses undetected_chromedriver
3. **Delays**: Built-in delays prevent detection
4. **Respect robots.txt**: Check Google's terms
5. **Data Privacy**: Handle scraped data responsibly

---

## Backup & Recovery

### Automatic Backups

The scraper automatically creates `.csv.bak` files when overwriting.

### Manual Backup

```bash
# Backup before running
cp result.csv result.csv.backup.$(date +%Y%m%d)

# Restore from backup
cp result.csv.backup.20250111 result.csv
```

---

## Scaling

### Horizontal Scaling

Run multiple instances with different queries:

```bash
# Instance 1
python start.py -s "Coffee shops in New York" -o ny_coffee.csv &

# Instance 2
python start.py -s "Coffee shops in LA" -o la_coffee.csv &

# Instance 3
python start.py -s "Coffee shops in Chicago" -o chicago_coffee.csv &
```

### Distributed Processing

Use task queues (Celery, RQ) for distributed scraping:

```python
from celery import Celery

app = Celery('scraper', broker='redis://localhost:6379')

@app.task
def scrape_location(query, output_file):
    # Run scraper
    pass
```

---

## Maintenance

### Regular Tasks

- **Daily**: Check logs for errors
- **Weekly**: Review output quality
- **Monthly**: Update dependencies
- **Quarterly**: Test with latest Chrome version

### Updates

```bash
# Update dependencies
pip install --upgrade -r requirements.txt

# Update Chrome
# (Handled automatically by undetected_chromedriver)
```

---

## Support

For issues or questions:
1. Check logs in `logs/scraper.log`
2. Review error messages
3. Check GitHub issues
4. Contact support

---

## License

See LICENSE file for details.

