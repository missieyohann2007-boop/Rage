import pygame
import sys

# --- CONSTANTES ---

CIEL = (200,200,200)
M = (100,40,200)
A = (10,190,210)
jeux = True
Player =(100,120,200)

# --- FENÊTRE ---

fenetre = pygame.display.set_mode((1200, 600))
pygame.display.set_caption("Jeu de combat - Street fighter like")
clock = pygame.time.Clock()
fenetre.fill(CIEL)

# --- Objet ---

class Joueur(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((40, 60))
        self.image.fill(Player)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.vx = 0
        self.vy = 0
        self.death = False


# --- CRÉATION DES ÉLÉMENTS ---
toutes_les_sprites = pygame.sprite.Group()
joueur = Joueur(100, 400)
toutes_les_sprites.add(joueur)

# --- JEUX ---

while jeux == True :
    
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            jeux = False          
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                fenetre.fill(M)


    pygame.display.flip()
    for sprite in toutes_les_sprites:
        rect_decal = sprite.rect.move(0,0)
        fenetre.blit(sprite.image, rect_decal)



pygame.quit()
sys.exit()   