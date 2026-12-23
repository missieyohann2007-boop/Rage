import pygame
import sys
import random

# --- CONSTANTES ---
A = (200,200,200)
B = (100,40,200)
C = (10,190,210)
D = (200,0,150)
E = (0,0,200)
F = (10,100,200)
G = (200,100,0)
Player1 =(100,120,200)
Player2 =(200,120,100)
Ground =(0,200,50)

jeux = True

Vitesse = 10
Vie_joueur1 = 100
Vie_joueur2 = 100
Dédats = 15 
Dégats_spéciaux = 25
Dégats_Bloqué = 15

Bloc_joueur1 = False
Bloc_joueur2 = False
Attack_joueur1 = False
Attack_joueur2 = False

# --- FENÊTRE ---
fenetre = pygame.display.set_mode((1200, 600))
pygame.display.set_caption("Jeu de combat - Street fighter like")
clock = pygame.time.Clock()
fenetre.fill(C)

# --- JOUEURS ---
class Joueur1(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((100, 150))
        self.image.fill(Player1)
        self.rect = self.image.get_rect()
        self.rect.x = 100 - x
        self.rect.y = 400 - y
        self.vx = 0
        self.vy = 0
        self.death = False

class Joueur2(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((100, 150))
        self.image.fill(Player2)
        self.rect = self.image.get_rect()
        self.rect.x = 1000 + x
        self.rect.y = 400 + y
        self.vx = 0
        self.vy = 0
        self.death = False


# --- MOUVEMENTS ---
def update(self, SOL):
    self.vy += 1
    if self.vy > 10:
        self.vy = 10
        self.rect.x += self.vx
        self._collision_x(SOL)

        self.rect.y += self.vy
        self._collision_y(SOL)


# --- MAPS ---
class Sol(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()
        self.image = pygame.Surface((1200,50))
        self.image.fill(Ground)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

# --- HITBOX ---

# --- CRÉATION DES ÉLÉMENTS ---
toutes_les_sprites = pygame.sprite.Group()
joueur1 = Joueur1(0, 0)
joueur2 = Joueur2(0, 0)
sol = Sol(0,550)
toutes_les_sprites.add(joueur1)
toutes_les_sprites.add(joueur2)
toutes_les_sprites.add(sol)

# --- JEUX ---
while jeux == True :
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            jeux = False
        # ACTIONS RAPIDES      
        if event.type == pygame.KEYDOWN:
            #-HAUT & BAS       
            if event.key == pygame.K_z:
                fenetre.fill(A)
            if event.key == pygame.K_s:    
                fenetre.fill(B)
            if event.key == pygame.K_UP:
                fenetre.fill(A)
            if event.key == pygame.K_DOWN:
                fenetre.fill(B)
            #-ATTACK & SUPER ATTACK
            if event.key == pygame.K_r:
                fenetre.fill(C)
            if event.key == pygame.K_t:
                fenetre.fill(D)
            if event.key == pygame.K_m:
                fenetre.fill(C)
            if event.key == pygame.K_l:
                fenetre.fill(D)
            

    # ACTION SUSPENDUES 
    #-DROITE & GAUCHE
    touches = pygame.key.get_pressed()
    joueur1.vx = 0
    if touches[pygame.K_q]:
        #fenetre.fill(E)
        joueur1.vx = 10
    if touches[pygame.K_d]:
        fenetre.fill(F)               
    if touches[pygame.K_LEFT]:
        fenetre.fill(E)
    if touches[pygame.K_RIGHT]:
        fenetre.fill(F)
    #-BLOCK
    if touches[pygame.K_y]:
        fenetre.fill(G)
    if touches[pygame.K_k]:
        fenetre.fill(G)

    joueur1.update(sol)

    pygame.display.flip()
    for sprite in toutes_les_sprites:
        rect_decal = sprite.rect.move(0,0)
        toutes_les_sprites.add(joueur1)
        toutes_les_sprites.add(joueur2)
        toutes_les_sprites.add(sol)
        fenetre.blit(sprite.image, rect_decal)

pygame.quit()
sys.exit()   