import pygame
from board import Board

# ---- 見た目設定 ----
SIZE = 3
TILE = 120
GAP = 8
PADDING = 20
TOP_UI = 70

WIDTH = PADDING * 2 + SIZE * TILE + (SIZE - 1) * GAP
HEIGHT = TOP_UI + PADDING + SIZE * TILE + (SIZE - 1) * GAP + PADDING

FPS = 60


def index_from_mouse(pos: tuple[int, int]) -> int | None:
    """マウス座標 -> タイルindex（0..8） 変換。盤面外ならNone"""
    x, y = pos
    board_left = PADDING
    board_top = TOP_UI + PADDING

    if x < board_left or y < board_top:
        return None
    x -= board_left
    y -= board_top

    cell = TILE + GAP
    col = x // cell
    row = y // cell
    if row < 0 or row >= SIZE or col < 0 or col >= SIZE:
        return None

    # GAP部分クリックは無視
    if (x % cell) >= TILE or (y % cell) >= TILE:
        return None

    return int(row * SIZE + col)


def direction_from_click(board: Board, clicked_index: int) -> str | None:
    """クリックしたタイルが空白の隣なら、Board.moveに渡す方向を返す"""
    b = board.blank_index
    s = board.size
    if clicked_index == b - s:
        return "up"
    if clicked_index == b + s:
        return "down"
    if clicked_index == b - 1 and (b % s) != 0:
        return "left"
    if clicked_index == b + 1 and (b % s) != (s - 1):
        return "right"
    return None


def draw(screen: pygame.Surface, board: Board, font: pygame.font.Font, small: pygame.font.Font, moves_count: int) -> None:
    screen.fill((18, 18, 22))

    # 上部テキスト
    info = f"Moves: {moves_count}   Click tiles.  R: shuffle  ESC: quit"
    txt = small.render(info, True, (220, 220, 220))
    screen.blit(txt, (PADDING, 20))

    # クリア表示
    if board.is_solved():
        solved = font.render("SOLVED!", True, (255, 240, 120))
        screen.blit(solved, (WIDTH - solved.get_width() - PADDING, 10))
        hint = small.render("Press R to shuffle again", True, (220, 220, 220))
        screen.blit(hint, (PADDING, 45))

    # マウス位置
    mx, my = pygame.mouse.get_pos()
    hover_idx = index_from_mouse((mx, my))

    # 盤面描画
    board_left = PADDING
    board_top = TOP_UI + PADDING

    for i, val in enumerate(board.tiles):
        row, col = divmod(i, board.size)
        x = board_left + col * (TILE + GAP)
        y = board_top + row * (TILE + GAP)

        rect = pygame.Rect(x, y, TILE, TILE)

        # 空白
        if val == 0:
            pygame.draw.rect(screen, (40, 40, 48), rect, border_radius=12)
            continue

        base = (85, 140, 255)
        hover = (120, 170, 255)
        color = base

        # 動かせるタイルのみハイライト
        if hover_idx == i:
            d = direction_from_click(board, i)
            if d is not None:
                color = hover

        pygame.draw.rect(screen, color, rect, border_radius=12)

        # 数字
        num = font.render(str(val), True, (10, 10, 14))
        nx = x + (TILE - num.get_width()) // 2
        ny = y + (TILE - num.get_height()) // 2
        screen.blit(num, (nx, ny))


def main() -> None:
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Slide Puzzle (3x3)")
    clock = pygame.time.Clock()

    font = pygame.font.SysFont(None, 64)
    small = pygame.font.SysFont(None, 26)

    board = Board(SIZE)
    board.shuffle(steps=80)
    moves_count = 0

    running = True
    while running:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                running = False

            elif e.type == pygame.KEYDOWN:
                if e.key == pygame.K_ESCAPE:
                    running = False
                elif e.key == pygame.K_r:
                    board.shuffle(steps=80)
                    moves_count = 0
                elif e.key == pygame.K_UP:
                    if board.move("up"):
                        moves_count += 1
                elif e.key == pygame.K_DOWN:
                    if board.move("down"):
                        moves_count += 1
                elif e.key == pygame.K_LEFT:
                    if board.move("left"):
                        moves_count += 1
                elif e.key == pygame.K_RIGHT:
                    if board.move("right"):
                        moves_count += 1

            elif e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
                idx = index_from_mouse(e.pos)
                if idx is not None and board.tiles[idx] != 0:
                    d = direction_from_click(board, idx)
                    if d is not None and board.move(d):
                        moves_count += 1

        draw(screen, board, font, small, moves_count)
        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
