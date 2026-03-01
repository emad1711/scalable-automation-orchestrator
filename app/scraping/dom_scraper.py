from playwright.sync_api import sync_playwright
import base64
import json

TARGET_URL = "https://example.com"
def scrape_site():
    all_images = []
    visible_images = []
    visible_text = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(TARGET_URL)

        page.wait_for_timeout(3000)

        # كل الصور
        images = page.query_selector_all("img")

        for img in images:
            src = img.get_attribute("src")
            if src and src.startswith("http"):
                try:
                    img_bytes = page.request.get(src).body()
                    encoded = base64.b64encode(img_bytes).decode()
                    all_images.append(encoded)

                    box = img.bounding_box()
                    if box and box["width"] > 0 and box["height"] > 0:
                        visible_images.append(encoded)

                except:
                    pass

        elements = page.query_selector_all("body *")

        for el in elements:
            text = el.inner_text().strip()
            box = el.bounding_box()

            if text and box and box["width"] > 0 and box["height"] > 0:
                visible_text.append(text)

        browser.close()

    with open("allimages.json", "w") as f:
        json.dump(all_images, f, indent=2)

    with open("visible_images_only.json", "w") as f:
        json.dump(visible_images, f, indent=2)

    with open("visible_text.json", "w") as f:
        json.dump(visible_text, f, indent=2)

    print("Scraping complete.")

