import pygame
import sys

A = 10
fenetre = pygame.display.set_mode((100, 100))
pygame.display.set_caption("Jeu de combat - Street fighter like")
clock = pygame.time.Clock()


while A > 1:

    pygame.time.wait(500)
    pygame.display.flip()
    A = A - 1



pygame.quit()
sys.exit()   