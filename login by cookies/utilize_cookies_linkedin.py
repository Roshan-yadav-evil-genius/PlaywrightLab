import json
from playwright.sync_api import sync_playwright
from playwright.sync_api import BrowserContext
from utils import load_cookies_from_file

# Headers extracted from the screenshot to match Edge browser fingerprint
headers = {
    "Accept": "*/*",
    "Accept-Encoding": "gzip, deflate, br, zstd",
    "Accept-Language": "en-US,en;q=0.9,en-IN;q=0.8",
    "Sec-Ch-Ua": '"Chromium";v="140", "Not=A?Brand";v="24", "Microsoft Edge";v="140"',
    "Sec-Ch-Ua-Mobile": "?0",
    "Sec-Ch-Ua-Platform": '"Windows"',
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-origin",
    "Referer": "https://www.linkedin.com/in/sundarpichai/"
}

# User-Agent from Edge browser
user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36 Edg/140.0.0.0"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context(
        user_agent=user_agent,
        extra_http_headers=headers,
        viewport={"width": 1920, "height": 1080}
    )
    load_cookies_from_file(context, "/home/roshan/main/TheOneEye/POC/PlaywrightLab/cookie_test/cookie_l.json")
    page = context.new_page()
    page.goto("https://www.linkedin.com/in/sundarpichai/")
    page.wait_for_load_state()
    page.wait_for_timeout(1000*60*5)  # just to see session works
    page.screenshot(path="outtput.png")
    browser.close()
