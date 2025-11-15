import json
from playwright.sync_api import sync_playwright
from utils import load_cookies_from_file


with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    load_cookies_from_file(context, "/home/roshan/main/TheOneEye/POC/PlaywrightLab/cookie_test/cookie.json")
    page = context.new_page()
    page.goto("https://www.freelancer.in/search/projects?projectLanguages=en&projectSkills=3,7,9,13,31,38,69,95,106,115,116,137,305,335,668,913,962")
    page.wait_for_load_state()
    page.wait_for_timeout(5000)  # just to see session works
    page.screenshot(path="outtput.png")
    browser.close()
