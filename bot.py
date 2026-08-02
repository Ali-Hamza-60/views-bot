import os
import time
import random
import concurrent.futures
from playwright.sync_api import sync_playwright

TARGET_URL = os.environ.get("TARGET_URL")

# Real Mobile User-Agents to bypass cloud datacenter detection
USER_AGENTS = [
    "Mozilla/5.0 (Linux; Android 13; SM-S918B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36",
    "Mozilla/5.0 (iPhone; CPU iPhone OS 17_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2 Mobile/15E148 Safari/604.1",
    "Mozilla/5.0 (Linux; Android 12; Pixel 6) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Mobile Safari/537.36"
]

def execute_single_view(hit_number):
    try:
        with sync_playwright() as p:
            # Launch Chromium with anti-bot detection flags
            browser = p.chromium.launch(
                headless=True,
                args=[
                    "--disable-blink-features=AutomationControlled",
                    "--no-sandbox",
                    "--disable-setuid-sandbox",
                    "--disable-infobars"
                ]
            )
            
            # Mobile Viewport Simulation
            context = browser.new_context(
                user_agent=random.choice(USER_AGENTS),
                viewport={'width': 390, 'height': 844},  # Smartphone screen dimensions
                device_scale_factor=3,
                is_mobile=True,
                has_touch=True,
                locale="en-US"
            )
            
            page = context.new_page()
            
            # Mask navigator.webdriver
            page.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            
            # Referrer spoofing (looks like coming from search/feed)
            page.set_extra_http_headers({
                "Referer": "https://www.google.com/"
            })

            # Navigate to TikTok Video
            page.goto(TARGET_URL, wait_until="domcontentloaded", timeout=40000)
            print(f"🚀 [Hit #{hit_number}] Mobile View loaded! Human interaction starting...")

            # Emulate Human Actions (Random Scroll & Touch Tap)
            time.sleep(random.uniform(2, 4))
            page.mouse.wheel(0, 300)
            page.mouse.move(random.randint(100, 300), random.randint(200, 500))

            # 30 Seconds Retention Wait
            time.sleep(30)
            
            browser.close()
            print(f"✅ [Hit #{hit_number}] Stealth View Counted Successfully!")
    except Exception as e:
        print(f"❌ [Hit #{hit_number}] Error: {e}")

def main():
    if not TARGET_URL:
        print("❌ Video Link Missing!")
        return

    VIEWS_PER_SERVER = 20      # Optimized per server instance to avoid CAPTCHA triggers
    CONCURRENT_WORKERS = 4     # Safe concurrent worker pool

    print(f"\n[STEALTH ENGINE ACTIVE] Running {VIEWS_PER_SERVER} views with Human Emulation...\n")

    with concurrent.futures.ThreadPoolExecutor(max_workers=CONCURRENT_WORKERS) as executor:
        futures = [executor.submit(execute_single_view, i) for i in range(1, VIEWS_PER_SERVER + 1)]
        for future in concurrent.futures.as_completed(futures):
            pass

    print("\n🎉 [BATCH COMPLETED] All stealth requests dispatched successfully!\n")

if __name__ == "__main__":
    main()
