from playwright.sync_api import BrowserContext
import json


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