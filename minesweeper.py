#モジュールインポート
import pygame
from pygame.locals import *
import sys

width = 600
height = 600
black = (0, 0, 0)
white = (255, 255, 255)


#0:未開封, 1:開封済, 2:旗
board = [[0, 0, 0],[0, 0, 0], [0, 0, 0]]

#メイン関数の定義
def main():
    pygame.init()
    cell_size = width // 3
    screen = pygame.display.set_mode((width,height))
    pygame.display.set_caption("Minesweeper")

    while (1):
        screen.fill(black)
        for row in range(3):
            for col in range(3):
                if board[row][col] == 1:
                    pygame.draw.rect(screen, white, (col * cell_size, row * cell_size, cell_size, cell_size))
                else:
                    pygame.draw.rect(screen, white, (col * cell_size, row * cell_size, cell_size, cell_size), 1)
        pygame.display.update()
        #イベント処理
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = event.pos
                row = my // cell_size
                col = mx // cell_size

    
if __name__ == "__main__":
    main()