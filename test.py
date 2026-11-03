import pygame
from sys import exit

game_width = 512 
game_height = 512

pygame.init()
window = pygame.display.set_mode((game_width, game_height))
pygame.display.set_caption("pygame test1")
clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    window.fill("pink")
    pygame.display.update()
    clock.tick(60)


#git add .
#git commit -m "what you changed"
#git push