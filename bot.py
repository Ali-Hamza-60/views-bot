import os
import time
import concurrent.futures
from playwright.sync_api import sync_playwright

TARGET_URL = os.environ.get("TARGET_URL")

# Single View Task with 30s Watch Time
def execute_single_view(hit_number):
    try:
        with sync_playwright() as p:
            # Playwright Headless Browser
            browser = p.chromium.launch(headless=True)
            context = browser.new_context(
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36",
                viewport={'width': 1280, 'height': 720}
            )
            page = context.new_page()
            
            # Target URL load karo
            page.goto(TARGET_URL, timeout=35000)
            print(f"🚀 [Hit #{hit_number}] Page Loaded! Retention timer active...")
            
            # 30 Seconds Retention Wait (For Real Watch Time & Views)
            time.sleep(30)
            
            browser.close()
            print(f"✅ [Hit #{hit_number}] 30s Watch Time Completed Successfully!")
    except Exception as e:
        print(f"❌ [Hit #{hit_number}] Failed: {e}")

def main():
    if not TARGET_URL:
        print("❌ Target URL link missing!")
        return

    TOTAL_VIEWS = 30  # Cloud Free Tier Target per Job Run
    CONCURRENT_WORKERS = 3  # Parallel instances (Server crash na ho)

    print(f"\n[ENGINE LAUNCHED] Target: {TOTAL_VIEWS} Views with 30s Watch Time for: {TARGET_URL}\n")

    # ThreadPoolExecutor se parallel execution (Fast + Safe for Cloud RAM)
    with concurrent.futures.ThreadPoolExecutor(max_workers=CONCURRENT_WORKERS) as executor:
        futures = [executor.submit(execute_single_view, i) for i in range(1, TOTAL_VIEWS + 1)]
        
        for future in concurrent.futures.as_completed(futures):
            pass

    print("\n🎉 [BATCH COMPLETED] All 30s watch-time views dispatched successfully!\n")

if __name__ == "__main__":
    main()
