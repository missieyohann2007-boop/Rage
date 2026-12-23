import pygame
import sys
import random

# --- CONSTANTES ---
A = (200,200,200)
B = (100,40,200)
C = (10,190,210)
D = (200,0,150)
E = (0,200,200)
F = (10,100,200)
G = (200,100,0)
Player1 =(200,0,0)
Player2 =(0,0,200)
Bullet1 =(100,10,10)
Bullet2 =(100,10,10)
Ground =(0,200,50)
saute = False

double_saut1 = True

SAL = (0,550)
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
saut = False
# --- FENÊTRE ---
fenetre = pygame.display.set_mode((1200, 600))
pygame.display.set_caption("Jeu de combat - Street fighter like")
clock = pygame.time.Clock()

# --- JOUEURS ---
class Joueur1(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((50, 75))
        self.image.fill(Player1)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.vx = 0
        self.vy = 0
        self.death = False
    
    def update(self, SOL):
        self.vy += 1
        if self.vy > 10:
            self.vy = 10

        self.rect.x += self.vx
        self._collision_x(SOL)

        self.rect.y += self.vy
        self._collision_y(SOL)

    def _collision_x(self, plateformes):
        for p in plateformes:
            if self.rect.colliderect(p.rect):
                if self.vx > 0:
                    self.rect.right = p.rect.left
                elif self.vx < 0:
                    self.rect.left = p.rect.right

    def _collision_y(self, plateformes):
        for p in plateformes:
            if self.rect.colliderect(p.rect):
                if self.vy > 0:
                    self.rect.bottom = p.rect.top
                    self.vy = 0
                    self.saute = False
                elif self.vy < 0:
                    self.rect.top = p.rect.bottom
                    self.vy = 0

class Joueur2(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((50, 75))
        self.image.fill(Player2)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.vx = 0
        self.vy = 0
        self.death = False

    def update(self, SOL):
        self.vy += 1
        if self.vy > 10:
            self.vy = 10

        self.rect.x += self.vx
        self._collision_x(SOL)

        self.rect.y += self.vy
        self._collision_y(SOL)

    def _collision_x(self, plateformes):
        for p in plateformes:
            if self.rect.colliderect(p.rect):
                if self.vx > 0:
                    self.rect.right = p.rect.left
                elif self.vx < 0:
                    self.rect.left = p.rect.right

    def _collision_y(self, plateformes):
        for p in plateformes:
            if self.rect.colliderect(p.rect):
                if self.vy > 0:
                    self.rect.bottom = p.rect.top
                    self.vy = 0
                    self.saute = False
                elif self.vy < 0:
                    self.rect.top = p.rect.bottom
                    self.vy = 0

# --- BALL ---
class Ball1(pygame.sprite.Sprite):  
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((25, 25))
        self.image.fill(Bullet1)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.vx = 0
        self.vy = 0



# --- MAPS ---
class Sol(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()
        self.image = pygame.Surface((1200,50))
        self.image.fill(Ground)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

# --- CRÉATION DES ÉLÉMENTS ---
toutes_les_sprites = pygame.sprite.Group()
joueur1 = Joueur1(100, 300)
joueur2 = Joueur2(1000, 300)
sol = Sol(0,575)
ground = pygame.sprite.Group()
toutes_les_sprites.add(joueur1)
toutes_les_sprites.add(joueur2)
toutes_les_sprites.add(sol)
ground.add(sol)

# --- JEUX ---
while jeux == True :
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            jeux = False
        # ACTIONS RAPIDES      
        if event.type == pygame.KEYDOWN:
            #-HAUT & BAS       
            if event.key == pygame.K_z and joueur1.vy == 0:
                joueur1.vy = -20
                if event.key == pygame.K_z and double_saut1 == True:
                    joueur1.vy == -20    
            if event.key == pygame.K_s:    
                print("CROUCH1")
                joueur1.vy += 10
            if event.key == pygame.K_UP:
                print("JUMP2")
                joueur2.vy = -10
            if event.key == pygame.K_DOWN:
                print("CROUCH2")
            #-ATTACK & SUPER ATTACK
            if event.key == pygame.K_r:
                print("ATTACK1")
                ball1 = Ball1(joueur1.rect.x,joueur1.rect.y)
                toutes_les_sprites.add(ball1)
                pygame.display.flip()
            if event.key == pygame.K_t:
                print("SUP_ATTACK1")
            if event.key == pygame.K_m:
                print("ATTACK2")
            if event.key == pygame.K_l:
                print("SUP_ATTACK2")
            
    # ACTION SUSPENDUES
    #-DROITE & GAUCHE
    touches = pygame.key.get_pressed()

    if joueur1.vx < 0:
        joueur1.vx += 1
    elif joueur1.vx > 0:
        joueur1.vx -= 1
    if joueur2.vx < 0:
        joueur2.vx += 1
    elif joueur2.vx > 0:
        joueur2.vx -= 1

    if touches[pygame.K_q]:
        joueur1.vx = -10
    if touches[pygame.K_d]:
        joueur1.vx = 10             
    if touches[pygame.K_LEFT]:
        joueur2.vx = -10
    if touches[pygame.K_RIGHT]:
        joueur2.vx = 10
    #-BLOCK
    if touches[pygame.K_y]:
        print("BLOC1")
    if touches[pygame.K_k]:
        print("BLOC2")

    joueur1.update(ground)
    joueur2.update(ground)
    
    fenetre.fill(C)
    for sprite in toutes_les_sprites:
        rect_decal = sprite.rect.move(0,0)
        fenetre.blit(sprite.image, rect_decal) 
        
    pygame.display.flip()

pygame.quit()
sys.exit() 