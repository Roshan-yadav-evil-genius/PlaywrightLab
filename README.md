# PlaywrightLab

![Playwright Logo](https://testrigor.com/wp-content/uploads/2023/04/playwright-logo.png)

## Project Overview

PlaywrightLab is a playground project for testing and experimenting with Playwright browser automation. This repository serves as a knowledge base for discovering new techniques, testing anti-detection methods, and documenting how-to guides for future reference.

## Project Structure

### Core Scripts

1. **wait_for_close.py** - Manual browser control with stealth options
   - Demonstrates basic browser launch with anti-automation flags
   - Waits for manual browser close event
   - Uses custom user agent

2. **page in opencv.py** - Real-time browser feed using OpenCV
   - Captures browser screenshots continuously
   - Displays live feed in OpenCV window with FPS counter
   - Demonstrates async Playwright with concurrent tasks

3. **extension_utilization.py** - Chrome extension integration
   - Loads and interacts with Chrome extensions (LinkedIn posts export)
   - Uses persistent browser context
   - Demonstrates service worker interaction
   - Comprehensive stealth options for anti-detection

4. **crawl4ai_test.py** - Web crawling with crawl4ai library
   - Simple example of using crawl4ai for web scraping
   - Saves results to markdown file

### Cookie-Based Authentication

**login by cookies/** directory contains scripts for session management:

- **utilize_cookies_linkedin.py** - LinkedIn authentication via cookies
  - Loads cookies from JSON file
  - Uses Edge browser fingerprint headers
  - Demonstrates cookie-based session persistence

- **utilize_cookies_freelancer.py** - Freelancer.com authentication (similar pattern)

- **utils.py** - Cookie loading utility
  - Converts browser cookie JSON to Playwright format
  - Handles expiration dates and sameSite attributes

### Data Files

- **prospects.csv** - Sample data with LinkedIn profiles and company information

## Key Discoveries & Techniques

### Anti-Detection Methods

- Disabling automation-controlled features: `--disable-blink-features=AutomationControlled`
- Custom user agents for different browsers/OS combinations
- Browser fingerprint matching (headers, viewport, user agent)
- Persistent browser contexts for session management

### Extension Integration

- Loading Chrome extensions in Playwright
- Accessing extension service workers
- Interacting with extension popups and dashboards

### Cookie Management

- Converting browser cookie exports to Playwright format
- Handling cookie attributes (sameSite, secure, httpOnly)
- Expiration date conversion from Unix timestamp

### Real-time Browser Monitoring

- Continuous screenshot capture
- OpenCV integration for live feed display
- Async/await patterns for concurrent operations

## Dependencies

```txt
playwright
opencv-python
numpy
crawl4ai
```

## Setup

1. Install dependencies:
```bash
pip install playwright opencv-python numpy crawl4ai
playwright install chromium
```

2. For cookie-based authentication, export cookies from your browser and save as JSON files in the `login by cookies/` directory.

3. For extension utilization, place Chrome extension folders in the `extensions/` directory.

## Usage Examples

### Manual Browser Control

```bash
python wait_for_close.py
```

### Real-time Browser Feed

```bash
python "page in opencv.py"
```

### LinkedIn Cookie Authentication

```bash
cd "login by cookies"
python utilize_cookies_linkedin.py
```

### Extension Utilization

```bash
python extension_utilization.py
```

## Notes

- This is a playground project - code may not be production-ready
- Some scripts require manual interaction (browser windows, input prompts)
- Cookie files and extension paths need to be configured for your environment
- Stealth techniques are documented for learning purposes

## Future Enhancements

- Add more anti-detection techniques
- Document proxy rotation methods
- Add examples of handling CAPTCHAs
- Create reusable utility modules

