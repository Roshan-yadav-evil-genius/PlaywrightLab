import asyncio
import cv2
import numpy as np
import time
from collections import deque
from playwright.async_api import async_playwright

async def capture_frames(page, frame_queue, stop_event):
    """Continuously capture screenshots and put them in queue."""
    while not stop_event.is_set():
        img_bytes = await page.screenshot(full_page=False)
        frame_queue.append(img_bytes)
        # keep queue small to avoid memory build-up
        if len(frame_queue) > 2:
            frame_queue.popleft()

async def display_frames(frame_queue, stop_event):
    """Display frames from queue using OpenCV."""
    prev_time = time.time()
    fps = 0
    frame_count = 0

    while not stop_event.is_set():
        if frame_queue:
            img_bytes = frame_queue.popleft()
            np_img = np.frombuffer(img_bytes, np.uint8)
            frame = cv2.imdecode(np_img, cv2.IMREAD_COLOR)

            # FPS calculation
            frame_count += 1
            current_time = time.time()
            elapsed = current_time - prev_time
            if elapsed >= 1.0:
                fps = frame_count / elapsed
                frame_count = 0
                prev_time = current_time

            # Draw FPS text (top-right corner)
            text = f"FPS: {fps:.1f}"
            (text_w, text_h), _ = cv2.getTextSize(
                text, cv2.FONT_HERSHEY_SIMPLEX, 0.7, 2)
            cv2.putText(frame, text, (frame.shape[1] - text_w - 10, text_h + 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

            cv2.imshow("Browser Feed", frame)

        # Wait a millisecond to handle key events
        if cv2.waitKey(1) & 0xFF == ord('q'):
            stop_event.set()
            break

        # tiny yield to keep event loop responsive
        await asyncio.sleep(0)

    cv2.destroyAllWindows()

async def main():
    frame_queue = deque()
    stop_event = asyncio.Event()

    async with async_playwright() as p:
        browser = await p.chromium.launch(
            headless=False,
            args=["--disable-blink-features=AutomationControlled"]
        )
        context = await browser.new_context(
            viewport={"width": 960, "height": 540},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                       "AppleWebKit/537.36 (KHTML, like Gecko) "
                       "Chrome/140.0.0.0 Safari/537.36"
        )
        page = await context.new_page()
        await page.goto("https://www.testufo.com/animation-time-graph")

        print("✅ Manual browser is open. Press 'q' in OpenCV window to quit.")

        # Run both tasks concurrently
        capture_task = asyncio.create_task(capture_frames(page, frame_queue, stop_event))
        display_task = asyncio.create_task(display_frames(frame_queue, stop_event))

        await asyncio.wait([capture_task, display_task], return_when=asyncio.FIRST_COMPLETED)
        stop_event.set()

        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
