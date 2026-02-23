# Slide Puzzle (3x3) - Pygame

Python + Pygame で作成した 3×3 スライドパズル（8パズル）です。  
クリック操作でタイルを動かし、完成形（1〜8 + 空白）を目指します。

## Demo

![screenshot](./docs/screenshot.png)

## Features

- タイルをクリックして移動（空白の隣のみ動作）
- `R` キーでシャッフル（必ず解ける盤面を生成）
- 手数（Moves）カウント表示
- クリア判定（SOLVED! 表示）

## Controls

- **クリック**：タイル移動（空白の隣のみ）
- **R**：シャッフル（手数カウントリセット）
- **ESC**：終了
- （おまけ）矢印キー：上下左右に移動

## Tech Stack

- Python 3.x
- Pygame

## How to Run

```bash
pip install pygame
python main.py