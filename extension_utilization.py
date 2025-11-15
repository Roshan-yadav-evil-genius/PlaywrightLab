from playwright.sync_api import sync_playwright
import time
import os
from urllib.parse import urlparse, urlunparse, urlencode


target_url = "https://www.linkedin.com/in/amrit5"
postContent = "//div[@class='scaffold-finite-scroll__content']//li[not(contains(@class,' ')) and not(contains(@class,'_'))  and not(contains(@class,'-'))]//span[contains(@class,'break-words')]/span[@dir='ltr']"
path_to_extension = "./extensions/li-posts-export-v2.4.1-production"
params = {
    "url": target_url,
    "cnt": "20"
}
query_string = urlencode(params)

download_folder = "./downloads"  # Change this to your desired download folder

# Create download folder if it doesn't exist
os.makedirs(download_folder, exist_ok=True)

def open_target_url():

    with sync_playwright() as p:
        # Create persistent context directory
        context_dir = "./browser_context"

        # Launch browser with persistent context and stealth options
        context = p.chromium.launch_persistent_context(
            user_data_dir=context_dir,
            headless=False,  # Set headless=True to run without UI
            viewport={'width': 1280, 'height': 720},
            downloads_path=download_folder,
            # Stealth options to avoid detection
            args=[
                '--no-sandbox',
                '--disable-blink-features=AutomationControlled',
                '--disable-dev-shm-usage',
                '--disable-web-security',
                '--disable-features=VizDisplayCompositor',
                '--disable-plugins-discovery',
                '--disable-default-apps',
                '--disable-background-timer-throttling',
                '--disable-backgrounding-occluded-windows',
                '--disable-renderer-backgrounding',
                '--disable-field-trial-config',
                '--disable-back-forward-cache',
                '--disable-ipc-flooding-protection',
                '--no-first-run',
                '--no-default-browser-check',
                '--disable-component-extensions-with-background-pages',
                '--disable-background-networking',
                '--disable-sync',
                '--metrics-recording-only',
                '--no-report-upload',
                '--disable-logging',
                '--disable-gpu-logging',
                '--silent',
                '--disable-gpu',
                '--disable-software-rasterizer',
                '--disable-background-timer-throttling',
                '--disable-client-side-phishing-detection',
                '--disable-hang-monitor',
                '--disable-prompt-on-repost',
                '--disable-domain-reliability',
                '--disable-component-update',
                '--disable-features=TranslateUI',
                '--disable-ipc-flooding-protection',
                f"--disable-extensions-except={path_to_extension}",
                f"--load-extension={path_to_extension}",
                '--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
            ],
            # Additional context options
            ignore_https_errors=True,
            java_script_enabled=True,
            accept_downloads=True,
            bypass_csp=True,
            color_scheme='light',
            reduced_motion='no-preference',
            forced_colors='none'
        )

        # profile reach out
        page = context.new_page()
        page.goto(target_url)
        page.wait_for_load_state()

        # Extension Execution
        service_workers = context.service_workers

        if len(service_workers) == 0:
            service_workers = context.wait_for_event("serviceworker")

        for sw in service_workers:
            url = sw.url
            extension_popup_path = url.replace("background", "popup").replace(".mjs", ".html")
            extension_dashboard_path = url.replace("background", "dashboard").replace(".mjs", ".html")
            parsed = urlparse(extension_dashboard_path)
            full_url = urlunparse((
                parsed.scheme,
                parsed.netloc,
                parsed.path,
                parsed.params,
                query_string,
                "/"  # this is the fragment, can set "#/" if needed
            ))
            page = context.new_page()
            page.goto(full_url)
            page.wait_for_selector("//button").click()
            print("ready To Download")
            print("Service worker URL:", url)

        # Keep the browser open for a few seconds to see the result
        input("Enter To close:")

        # Close the context (this will save the session data)
        context.close()
        print("Browser context closed and saved")


if __name__ == "__main__":
    open_target_url()
