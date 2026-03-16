# kamipro_bot

`pyautogui` と画像認識でブラウザゲームを周回するための最小構成スクリプトです。

## セットアップ

```bash
python -m venv .venv
source .venv/bin/activate
pip install pyautogui opencv-python pillow
```

## 使い方

1. `images/` に必要な画像テンプレートを置く（例: `challenge.png` など）
2. 解像度・UI表示倍率を固定してゲーム画面を開く
3. 実行

```bash
python kamipro_bot.py --loops 10
```

## 主要ファイル

- `screenbot.py`: 画像検出 / クリック / スクロール / 待機 / デバッグスクリーンショット
- `kamipro_bot.py`: 周回フロー

## 注意

- ゲームの利用規約に反しない範囲で利用してください。
- 誤クリック防止のため、`pyautogui.FAILSAFE = True` を有効化しています（マウスを左上に移動で停止）。
