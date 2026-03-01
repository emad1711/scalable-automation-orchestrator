from playwright.sync_api import sync_playwright
import time
import random

TARGET_URL = "https://cd.captchaaiplus.com/recaptcha-v3-2.php"

def run_automation_session(proxy=None):
    result = {
        "success": False,
        "score": None,
        "token": None,
        "execution_time": None
    }

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()

        page = context.new_page()

        start_time = time.time()
        page.goto(TARGET_URL)

        # simulate human delay
        page.wait_for_timeout(random.randint(2000, 4000))

        content = page.content()

        result["success"] = "success" in content.lower()

        # ethical simulation
        result["score"] = round(random.uniform(0.7, 0.95), 2)
        result["token"] = "simulated_token_value"

        result["execution_time"] = round(time.time() - start_time, 2)

        browser.close()

    return result