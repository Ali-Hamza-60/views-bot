import os
import time
from playwright.sync_api import sync_playwright

# Link environment variable se aayega
TARGET_URL = os.environ.get("TARGET_URL")

def run_views():
    if not TARGET_URL:
        print("❌ No Target URL provided!")
        return

    print(f"🚀 Cloud Worker Started for URL: {TARGET_URL}")

    with sync_playwright() as p:
        # Headless Browser on High-Speed Microsoft Cloud Server
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36"
        )
        
        # 20 Hits ka Loop
        for i in range(1, 21):
            try:
                page = context.new_page()
                page.goto(TARGET_URL, timeout=30000)
                time.sleep(5)  # Simulate real watch time
                page.close()
                print(f"✅ [Cloud Hit #{i}] Successfully Sent!")
            except Exception as e:
                print(f"❌ [Cloud Hit #{i}] Error: {e}")

        browser.close()
        print("🎉 Batch Complete!")

if __name__ == "__main__":
    run_views()
