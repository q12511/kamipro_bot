import datetime
import os
import random
import sys
import time

import pyautogui

BASE = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(BASE, "images")
DEBUG_DIR = os.path.join(BASE, "debug")

CONFIDENCE = 0.8
SCAN_INTERVAL = 0.5


def _img(path: str) -> str:
    return os.path.join(IMG_DIR, path)


def _sleep_jitter(base: float, spread: float = 0.2) -> None:
    delay = max(0.0, base + random.uniform(-spread, spread))
    time.sleep(delay)


def debug_screenshot(prefix: str = "error") -> str:
    os.makedirs(DEBUG_DIR, exist_ok=True)
    ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = os.path.join(DEBUG_DIR, f"{prefix}_{ts}.png")
    pyautogui.screenshot(filename)
    print(f"[DEBUG] screenshot saved: {filename}")
    return filename


def exists(img: str, timeout: float = 0) -> pyautogui.Point | None:
    start = time.time()
    while True:
        pos = pyautogui.locateCenterOnScreen(
            _img(img),
            confidence=CONFIDENCE,
            grayscale=True,
        )
        if pos:
            return pos

        if timeout == 0:
            return None

        if time.time() - start > timeout:
            return None

        time.sleep(SCAN_INTERVAL)


def click(img: str, jitter: int = 6, timeout: float = 0) -> None:
    pos = exists(img, timeout=timeout)
    if pos is None:
        print(f"[ERROR] image not found: {img}")
        debug_screenshot("click_fail")
        sys.exit(1)

    x = pos.x + random.randint(-jitter, jitter)
    y = pos.y + random.randint(-jitter, jitter)

    pyautogui.moveTo(x, y, duration=random.uniform(0.05, 0.2))
    pyautogui.click()
    _sleep_jitter(0.2, 0.1)


def wait(arg: str | int | float, timeout: float = 999999) -> None:
    if isinstance(arg, (int, float)):
        time.sleep(arg)
        return

    if exists(arg, timeout) is None:
        print(f"[ERROR] wait failed: {arg}")
        debug_screenshot("wait_fail")
        sys.exit(1)


def scroll(amount: int = -600, x: int = 1200, y: int = 600) -> None:
    pyautogui.moveTo(x, y)
    pyautogui.scroll(amount)
    _sleep_jitter(0.5, 0.2)
