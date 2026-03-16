import argparse
import random
import time

from screenbot import click, exists, scroll, wait


# 画面サイズ依存のため pyautogui のフェイルセーフを有効化
# マウスを左上に持っていくと強制停止できる
import pyautogui

pyautogui.FAILSAFE = True


def select_friend() -> None:
    wait(1)
    if exists("friend.png", 5):
        click("friend.png")
    else:
        scroll()
        wait(1)
        click("friend.png", timeout=5)
    wait(2)


def run(loop_count: int) -> None:
    wait(2)

    click("challenge.png", timeout=10)

    if exists("AP.png", 15):
        wait(1)
        click("use.png", timeout=10)

    for i in range(loop_count):
        print(f"[INFO] run {i + 1}/{loop_count}")
        select_friend()

        click("quest.png", timeout=10)

        wait(2)
        click("attack.png", timeout=20)

        if exists("ok.png", 60 * 10):
            click("ok.png")

        wait(1 + random.uniform(0, 0.5))
        click("retry.png", timeout=15)

        time.sleep(random.uniform(0.8, 1.4))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="神プロ周回の簡易自動化")
    parser.add_argument("--loops", type=int, default=10, help="周回数")
    args = parser.parse_args()

    run(args.loops)
