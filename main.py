import pygame
import random

pygame.init()

# --- 設定 ---
row, col = 20, 20
tile_size = 30
bomb_count = 50
screen = pygame.display.set_mode((col * tile_size, row * tile_size))
pygame.display.set_caption("Mine Sweeper")

# 色
WHITE, GRAY, BLACK, RED, BLUE = (255,255,255), (200,200,200), (0,0,0), (255,0,0), (0,0,255)
font = pygame.font.SysFont(None, 30)

# 盤面データ
bomb_map = [[0 for _ in range(col)] for _ in range(row)]
game_map = [[0 for _ in range(col)] for _ in range(row)]

first_click = True
active = True  # ゲームが継続中かどうかを管理するフラグ

# --- 処理の定義 ---

def place_bombs(first_r, first_c):
    """最初のクリックとその周囲を除いて爆弾を配置する"""
    count = 0
    safe_zones = [(first_r + i, first_c + j) for i in range(-1, 2) for j in range(-1, 2)]

    while count < bomb_count:
        r, c = random.randint(0, row - 1), random.randint(0, col - 1)
        if bomb_map[r][c] == 0 and (r, c) not in safe_zones:
            bomb_map[r][c] = -1
            count += 1

    # 周囲の爆弾数を計算
    for r in range(row):
        for c in range(col):
            if bomb_map[r][c] == 0:
                bomb_map[r][c] = sum(1 for i in range(-1, 2) for j in range(-1, 2)
                                   if 0 <= r+i < row and 0 <= c+j < col and bomb_map[r+i][c+j] == -1)

def reveal_empty_cells(r, c):
    """周囲に爆弾がない場合に連鎖的にタイルを開く"""
    if not (0 <= r < row and 0 <= c < col) or game_map[r][c] == 1:
        return
    game_map[r][c] = 1
    if bomb_map[r][c] == 0:
        for i in range(-1, 2):
            for j in range(-1, 2):
                reveal_empty_cells(r + i, c + j)

# --- メインループ ---
run = True
clock = pygame.time.Clock()

while run:
    screen.fill(WHITE)

    # 盤面の描画
    for r in range(row):
        for c in range(col):
            rect = pygame.Rect(c * tile_size, r * tile_size, tile_size, tile_size)
            if game_map[r][c] == 1:
                if bomb_map[r][c] == -1:
                    pygame.draw.rect(screen, RED, rect) # 爆弾（赤色）
                else:
                    pygame.draw.rect(screen, WHITE, rect) # 安全（白色）
                    if bomb_map[r][c] > 0:
                        text = font.render(str(bomb_map[r][c]), True, BLUE)
                        screen.blit(text, (c * tile_size + 8, r * tile_size + 2))
            elif game_map[r][c] == 2:
                pygame.draw.rect(screen, GRAY, rect)
                # 旗の代わりとなる緑色の小さな印
                pygame.draw.rect(screen, (0, 200, 0), (c * tile_size + 10, r * tile_size + 10, 10, 10))
            else:
                pygame.draw.rect(screen, GRAY, rect) # 閉じている（灰色）
            
            pygame.draw.rect(screen, BLACK, rect, 1) # 枠線

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        
        # ゲームが有効な（爆弾を踏んでいない）場合のみ入力を受け付ける
        if active and event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = pygame.mouse.get_pos()
            cr, cc = my // tile_size, mx // tile_size
            
            if 0 <= cr < row and 0 <= cc < col:
                # 左クリック：タイルを開く
                if event.button == 1:
                    if game_map[cr][cc] == 0:
                        if first_click:
                            place_bombs(cr, cc)
                            first_click = False
                        
                        # 爆弾を踏んだ場合の処理
                        if bomb_map[cr][cc] == -1:
                            active = False # 以降の入力を無効化
                            for r in range(row):
                                for c in range(col):
                                    if bomb_map[r][c] == -1:
                                        game_map[r][c] = 1 # 全ての爆弾を表示
                        else:
                            reveal_empty_cells(cr, cc)
                
                # 右クリック：旗を立てる
                elif event.button == 3:
                    if game_map[cr][cc] == 0:
                        game_map[cr][cc] = 2
                    elif game_map[cr][cc] == 2:
                        game_map[cr][cc] = 0

    pygame.display.update()
    clock.tick(60)

pygame.quit()