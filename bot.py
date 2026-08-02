import os
import time
import concurrent.futures
from playwright.sync_api import sync_playwright

TARGET_URL = os.environ.get("TARGET_URL")

def execute_single_view(hit_number):
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            context = browser.new_context(
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36",
                viewport={'width': 1280, 'height': 720}
            )
            page = context.new_page()
            page.goto(TARGET_URL, timeout=35000)
            print(f"🚀 [Hit #{hit_number}] Watch timer active...")
            
            # 30 Seconds Retention Time
            time.sleep(30)
            
            browser.close()
            print(f"✅ [Hit #{hit_number}] 30s View Counted!")
    except Exception as e:
        print(f"❌ [Hit #{hit_number}] Error: {e}")

def main():
    if not TARGET_URL:
        print("❌ No Video URL provided!")
        return

    VIEWS_PER_SERVER = 50      # Target per instance
    CONCURRENT_WORKERS = 6     # 6 Parallel Tabs (Safe for RAM & CPU)

    print(f"\n[SERVER STARTED] Dispatching {VIEWS_PER_SERVER} views with {CONCURRENT_WORKERS} parallel tabs...\n")

    with concurrent.futures.ThreadPoolExecutor(max_workers=CONCURRENT_WORKERS) as executor:
        futures = [executor.submit(execute_single_view, i) for i in range(1, VIEWS_PER_SERVER + 1)]
        for future in concurrent.futures.as_completed(futures):
            pass

    print("\n🎉 [INSTANCE COMPLETE] All 50 views dispatched from this server!\n")

if __name__ == "__main__":
    main()
