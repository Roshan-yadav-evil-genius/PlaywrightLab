import json
from playwright.sync_api import sync_playwright
from playwright.sync_api import BrowserContext



def load_cookies_from_file(context: BrowserContext, file_path: str):
    """Load cookies from a JSON file into a Playwright browser context."""
    with open(file_path, "r") as f:
        cookies_json = json.load(f)

    playwright_cookies = []
    for c in cookies_json:
        cookie = {
            "name": c["name"],
            "value": c["value"],
            "domain": c["domain"],
            "path": c.get("path", "/"),
            "secure": c.get("secure", False),
            "httpOnly": c.get("httpOnly", False),
            "sameSite": (
                "None" if c.get("sameSite") in ["no_restriction", None]
                else c.get("sameSite").capitalize()
            ),
        }
        if "expirationDate" in c:
            cookie["expires"] = int(c["expirationDate"])
        playwright_cookies.append(cookie)

    context.add_cookies(playwright_cookies)


with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    load_cookies_from_file(context, "/home/roshan/main/TheOneEye/POC/PlaywrightLab/cookie.json")
    page = context.new_page()
    page.goto("https://www.freelancer.in/search/projects?projectLanguages=en&projectSkills=3,7,9,13,31,38,69,95,106,115,116,137,305,335,668,913,962")
    page.wait_for_load_state()
    page.wait_for_timeout(5000)  # just to see session works
    page.screenshot(path="outtput.png")
    browser.close()
