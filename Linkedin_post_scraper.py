from playwright.sync_api import sync_playwright
import time
import os

target_url="https://www.linkedin.com/in/amrit5/recent-activity/all/"
postContent="//div[@class='scaffold-finite-scroll__content']//li[not(contains(@class,' ')) and not(contains(@class,'_'))  and not(contains(@class,'-'))]//span[contains(@class,'break-words')]/span[@dir='ltr']"



def open_target_url():
    
    with sync_playwright() as p:
        # Create persistent context directory
        context_dir = "./browser_context"
        
        # Launch browser with persistent context and stealth options
        context = p.chromium.launch_persistent_context(
            user_data_dir=context_dir,
            headless=False,  # Set headless=True to run without UI
            viewport={'width': 1280, 'height': 720},
            # Stealth options to avoid detection
            args=[
                '--no-sandbox',
                '--disable-blink-features=AutomationControlled',
                '--disable-dev-shm-usage',
                '--disable-web-security',
                '--disable-features=VizDisplayCompositor',
                '--disable-extensions-except',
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
                '--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
            ],
            # Additional context options
            ignore_https_errors=True,
            java_script_enabled=True,
            accept_downloads=False,
            bypass_csp=True,
            color_scheme='light',
            reduced_motion='no-preference',
            forced_colors='none'
        )
        
        # Get the first page or create a new one
        pages = context.pages
        if pages:
            page = pages[0]
        else:
            page = context.new_page()
        
        
        # Navigate to the target URL
        print(f"Opening URL: {target_url}")
        page.goto(target_url)
        
        
        # Optional: Take a screenshot
        page.screenshot(path="screenshot.png")
        print("Screenshot saved as screenshot.png")
        
        # Keep the browser open for a few seconds to see the result
        input("Enter To close:")
        
        # Close the context (this will save the session data)
        context.close()
        print("Browser context closed and saved")

if __name__ == "__main__":
    open_target_url()
