import pygame
import sys
import random
#________________________________________________________________________________________________________________________________________
# --- CONSTANTES ---
Ciel = (10,190,210) 
Player1 =(200,0,0)
Player2 =(0,0,200)
Bullet1 =(100,10,10)
Bullet2 =(10,10,100)
Ground =(0,200,50)

victoire = False
jeux = True
randomness = random.random()
randomx = random.random()*1190

Droit = 1
Gauche = -1
Vitesse = 10
Dégats = 15
Dégats_Bloqué = 15

direction_joueur1 = Droit
direction_joueur2 = Gauche
# --- FENÊTRE ---
fenetre = pygame.display.set_mode((1200, 600))
pygame.display.set_caption("Jeu de combat - Street fighter like")
clock = pygame.time.Clock()
#________________________________________________________________________________________________________________________________________
# --- JOUEUR1 --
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
        self.vie = 100
        self.Ball_joueur1 = 3
        self.Ball_joueur1_detruit = 0

    def updateJ1(self, SOL,balles,Heal,munition):
        self.vy += 1
        if self.vy > 10:
            self.vy = 10

        self.rect.x += self.vx
        self._collision_x(SOL)

        self.rect.y += self.vy
        self._collision_y(SOL)
        
        hits = pygame.sprite.spritecollide(self, balles, True)
        if hits:
            self.vie -= 20
            joueur2.Ball_joueur2_detruit += 1
        
        hits2= pygame.sprite.spritecollide(self, Heal, True)
        if hits2:
            self.vie += 20

        hits3= pygame.sprite.spritecollide(self, munition, True)
        if hits3:
            if self.Ball_joueur1 == 0 and self.Ball_joueur1_detruit == 3:
                self.Ball_joueur1 = 3

    def _collision_x(self, plateformes):
        for p in plateformes:
            if self.rect.colliderect(p.rect):
                if self.vx > 0:
                    self.rect.right = p.rect.left
                elif self.vx < 0:
                    self.rect.left = p.rect.right

    def _collision_y(self, plateformes,):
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
        self.vie = 100
        self.Ball_joueur2 = 3
        self.Ball_joueur2_detruit = 0

    def updateJ2(self, SOL,balles,Heal,munition):
        self.vy += 1
        if self.vy > 10:
            self.vy = 10

        self.rect.x += self.vx
        self._collision_x(SOL)

        self.rect.y += self.vy
        self._collision_y(SOL)
        
        hits = pygame.sprite.spritecollide(self, balles, True)
        if hits:
            self.vie -= 20
            joueur1.Ball_joueur1_detruit += 1
        
        hits2= pygame.sprite.spritecollide(self, Heal, True)
        if hits2:
            self.vie += 20

        hits3= pygame.sprite.spritecollide(self, munition, True)
        if hits3:
            if self.Ball_joueur2 == 0 and self.Ball_joueur2_detruit == 3:
                self.Ball_joueur2 = 3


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

        
# --- BALL JOUEUR1 ---
class Ball1_1(pygame.sprite.Sprite):  
    def __init__(self, x, y,size):
        super().__init__()
        self.image = pygame.Surface((25*size, 25*size))
        self.image.fill(Bullet1)
        self.rect = self.image.get_rect()
        self.rect.x = x 
        self.rect.y = y
        self.vx = 0
        self.vy = 0
        self.range = 10

    def update1(self,speed,direction,enemy):
        self._collision_x(enemy)
        self.vx = speed*direction
        self.rect.x += self.vx

    def _collision_x(self, enemy):
        for p in enemy:
            if self.rect.colliderect(p.rect):
                if self.vx > 0:
                    self.rect.right = p.rect.left
                elif self.vx < 0:
                    self.rect.left = p.rect.right


class Ball1_2(pygame.sprite.Sprite):  
    def __init__(self, x, y,size):
        super().__init__()
        self.image = pygame.Surface((25*size, 25*size))
        self.image.fill(Bullet1)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.vx = 0
        self.vy = 0
        self.range = 100

    def update2(self,speed,direction,enemy):
        self._collision_x(enemy)
        self.vx = speed*direction
        self.rect.x += self.vx

    def _collision_x(self, enemy):
        for p in enemy:
            if self.rect.colliderect(p.rect):
                if self.vx > 0:
                    self.rect.right = p.rect.left
                elif self.vx < 0:
                    self.rect.left = p.rect.right

class Ball1_3(pygame.sprite.Sprite):  
    def __init__(self, x, y,size):
        super().__init__()
        self.image = pygame.Surface((25*size, 25*size))
        self.image.fill(Bullet1)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.vx = 0
        self.vy = 0
        self.range = 100

    def update3(self,speed,direction,enemy):
        self._collision_x(enemy)
        self.vx = speed*direction
        self.rect.x += self.vx

    def _collision_x(self, enemy):
        for p in enemy:
            if self.rect.colliderect(p.rect):
                if self.vx > 0:
                    self.rect.right = p.rect.left
                elif self.vx < 0:
                    self.rect.left = p.rect.right

# --- BALL JOUEUR2 ---
class Ball2_1(pygame.sprite.Sprite):  
    def __init__(self, x, y,size):
        super().__init__()
        self.image = pygame.Surface((25*size, 25*size))
        self.image.fill(Bullet2)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.vx = 0
        self.vy = 0
        self.range = 100

    def update4(self,speed,direction,enemy):
        self._collision_x(enemy)
        self.vx = speed*direction
        self.rect.x += self.vx

    def _collision_x(self, enemy):
        for p in enemy:
            if self.rect.colliderect(p.rect):
                if self.vx > 0:
                    self.rect.right = p.rect.left
                elif self.vx < 0:
                    self.rect.left = p.rect.right

class Ball2_2(pygame.sprite.Sprite):  
    def __init__(self, x, y,size):
        super().__init__()
        self.image = pygame.Surface((25*size, 25*size))
        self.image.fill(Bullet2)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.vx = 0
        self.vy = 0
        self.range = 100

    def update5(self,speed,direction,enemy):
        self._collision_x(enemy)
        self.vx = speed*direction
        self.rect.x += self.vx

    def _collision_x(self, enemy):
        for p in enemy:
            if self.rect.colliderect(p.rect):
                if self.vx > 0:
                    self.rect.right = p.rect.left
                elif self.vx < 0:
                    self.rect.left = p.rect.right

class Ball2_3(pygame.sprite.Sprite):  
    def __init__(self, x, y,size):
        super().__init__()
        self.image = pygame.Surface((25*size, 25*size))
        self.image.fill(Bullet2)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.vx = 0
        self.vy = 0
        self.range = 100

    def update6(self,speed,direction,enemy):
        self._collision_x(enemy)
        self.vx = speed*direction
        self.rect.x += self.vx

    def _collision_x(self, enemy):
        for p in enemy:
            if self.rect.colliderect(p.rect):
                if self.vx > 0:
                    self.rect.right = p.rect.left
                elif self.vx < 0:
                    self.rect.left = p.rect.right

# --- Bonus ---
class boite_à_munition(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()
        self.image = pygame.Surface((50,50))
        self.image.fill((0,0,0))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.vy = 0
        self.vx = 0

    def updateAmmo(self, SOL):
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

    def _collision_y(self, plateformes,):
        for p in plateformes:
            if self.rect.colliderect(p.rect):
                if self.vy > 0:
                    self.rect.bottom = p.rect.top
                    self.vy = 0
                    self.saute = False
                elif self.vy < 0:
                    self.rect.top = p.rect.bottom
                    self.vy = 0

class boite_de_soin(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()
        self.image = pygame.Surface((50,50))
        self.image.fill((255,255,255))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.vy = 0
        self.vx = 0

    def updateHeal(self, SOL):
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

    def _collision_y(self, plateformes,):
        for p in plateformes:
            if self.rect.colliderect(p.rect):
                if self.vy > 0:
                    self.rect.bottom = p.rect.top
                    self.vy = 0
                    self.saute = False
                elif self.vy < 0:
                    self.rect.top = p.rect.bottom
                    self.vy = 0


# --- MAPS ---
class mur_gauche(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()
        self.image = pygame.Surface((600,600))
        self.image.fill(Ground)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def update_MUR_G(self,balles1,balles2):
        hits = pygame.sprite.spritecollide(self, balles1, True)
        if hits:
            joueur1.Ball_joueur1_detruit += 1
        hits2 = pygame.sprite.spritecollide(self, balles2, True)
        if hits2:
            joueur2.Ball_joueur2_detruit += 1

class mur_droit(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()
        self.image = pygame.Surface((600,600))
        self.image.fill(Ground)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def update_MUR_D(self,balles1,balles2):
        hits = pygame.sprite.spritecollide(self, balles1, True)
        if hits:
            joueur1.Ball_joueur1_detruit += 1
        hits2 = pygame.sprite.spritecollide(self, balles2, True)
        if hits2:
            joueur2.Ball_joueur2_detruit += 1


class Sol(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()
        self.image = pygame.Surface((2000,50))
        self.image.fill(Ground)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

#________________________________________________________________________________________________________________________________________
# --- CRÉATION DES ÉLÉMENTS ---
toutes_les_sprites = pygame.sprite.Group()
Balles_joueur1 = pygame.sprite.Group()
Balles_joueur2 = pygame.sprite.Group()
Balles = pygame.sprite.Group()
ground = pygame.sprite.Group()
Heal = pygame.sprite.Group()
Reload = pygame.sprite.Group()
J1 = pygame.sprite.Group()
J2 = pygame.sprite.Group()
joueur1 = Joueur1(100, 300)
joueur2 = Joueur2(1000, 300)
sol = Sol(0,575)
Mur_gauche = mur_gauche(-640,0)
Mur_droit = mur_droit(1240,0)
ball1 = Ball1_1(joueur1.rect.x,joueur1.rect.y,1)
ball2 = Ball1_2(joueur1.rect.x,joueur1.rect.y,1)
ball3 = Ball1_3(joueur1.rect.x,joueur1.rect.y,1)
ball4 = Ball2_1(joueur2.rect.x,joueur2.rect.y,1)
ball5 = Ball2_2(joueur2.rect.x,joueur2.rect.y,1)
ball6 = Ball2_3(joueur2.rect.x,joueur2.rect.y,1)
Boite_de_soin = boite_de_soin(randomx,0)
Boite_à_munition = boite_à_munition(randomx,0)
toutes_les_sprites.add(joueur1)
toutes_les_sprites.add(joueur2)
toutes_les_sprites.add(Mur_gauche)
toutes_les_sprites.add(Mur_droit)
Balles.add(ball1,ball2,ball3,ball4,ball5,ball6)
ground.add(sol,Mur_droit,Mur_gauche)
Heal.add(Boite_de_soin)
Reload.add(Boite_à_munition)
J1.add(joueur1,sol,Mur_droit,Mur_gauche)
J2.add(joueur2,sol,Mur_droit,Mur_gauche)
# --- JEUX ---
while jeux == True and victoire == False:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            jeux = False
        # ACTIONS RAPIDES      
        if event.type == pygame.KEYDOWN:
            #-HAUT & BAS       
            if event.key == pygame.K_z and joueur1.vy == 0:
                joueur1.vy = -20
            if event.key == pygame.K_s and joueur1.vy != 0:    
                joueur1.vy += 10
            if event.key == pygame.K_UP and joueur2.vy == 0:
                joueur2.vy = -20
            if event.key == pygame.K_DOWN and joueur2.vy != 0:
                joueur2.vy += 10
            #-ATTACK
            if event.key == pygame.K_r:
                if joueur1.Ball_joueur1 == 3:
                    ball1 = Ball1_1(joueur1.rect.x ,joueur1.rect.y,1)
                    Balles_joueur1.add(ball1)
                    joueur1.Ball_joueur1 -= 1
                elif joueur1.Ball_joueur1 == 2:
                    ball2 = Ball1_2(joueur1.rect.x,joueur1.rect.y,1)
                    Balles_joueur1.add(ball2)
                    joueur1.Ball_joueur1 -= 1
                elif joueur1.Ball_joueur1 == 1:
                    ball3 = Ball1_3(joueur1.rect.x,joueur1.rect.y,1)
                    Balles_joueur1.add(ball3)
                    joueur1.Ball_joueur1 -= 1
            if event.key == pygame.K_m:
                if joueur2.Ball_joueur2 == 3:
                    ball4 = Ball2_1(joueur2.rect.x,joueur2.rect.y,1)
                    Balles_joueur2.add(ball4)
                    joueur2.Ball_joueur2 -= 1
                elif joueur2.Ball_joueur2 == 2:
                    ball5 = Ball2_2(joueur2.rect.x,joueur2.rect.y,1)
                    Balles_joueur2.add(ball5)
                    joueur2.Ball_joueur2 -= 1
                elif joueur2.Ball_joueur2 == 1:
                    ball6 = Ball2_3(joueur2.rect.x,joueur2.rect.y,1)
                    Balles_joueur2.add(ball6)
                    joueur2.Ball_joueur2 -= 1
            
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

    joueur1.updateJ1(ground,Balles_joueur2,Heal,Reload)
    joueur2.updateJ2(ground,Balles_joueur1,Heal,Reload)
    ball1.update1(10,direction_joueur1,J2)
    ball2.update2(10,direction_joueur1,J2)
    ball3.update3(10,direction_joueur1,J2)
    ball4.update4(10,direction_joueur2,J1)
    ball5.update5(10,direction_joueur2,J1)
    ball6.update6(10,direction_joueur2,J1)
    Mur_droit.update_MUR_D(Balles_joueur1,Balles_joueur2)
    Mur_gauche.update_MUR_G(Balles_joueur1,Balles_joueur2)
    Boite_de_soin.updateHeal(ground)
    Boite_à_munition.updateAmmo(ground)

    if joueur1.rect.x < joueur2.rect.x :
        direction_joueur1 = Droit
        direction_joueur2 = Gauche
    else:
        direction_joueur1 = Gauche
        direction_joueur2 = Droit

    fenetre.fill(Ciel)
    for sprite in toutes_les_sprites:
        rect_decal = sprite.rect.move(0,0)
        fenetre.blit(sprite.image, rect_decal)
    for sprite in Balles_joueur1:
        rect_decal = sprite.rect.move(0,0)
        fenetre.blit(sprite.image, rect_decal)
    for sprite in Balles_joueur2:
        rect_decal = sprite.rect.move(0,0)
        fenetre.blit(sprite.image, rect_decal)
    for sprite in ground:
        rect_decal = sprite.rect.move(0,0)
        fenetre.blit(sprite.image, rect_decal)
    for sprite in Heal:
        rect_decal = sprite.rect.move(0,0)
        fenetre.blit(sprite.image, rect_decal)
    for sprite in Reload:
        rect_decal = sprite.rect.move(0,0)
        fenetre.blit(sprite.image, rect_decal)

    if joueur1.rect.x > 1180:
        joueur1.rect.x = -20
    elif joueur1.rect.x < -30:
        joueur1.rect.x = 1170
    elif joueur2.rect.x > 1180:
        joueur2.rect.x = -20
    elif joueur2.rect.x < -30:
        joueur2.rect.x = 1170

    randomness = random.random()
    randomness2 = random.random()
    randomx = random.random()*1190
    Boite_de_soin = boite_de_soin(randomx,0)
    Boite_à_munition = boite_à_munition(randomx,0)


    Heal.add(Boite_de_soin)
    Reload.add(Boite_à_munition)
        

    if joueur1.vie == 0:
        #victoire = True
        gagnant = 2
    elif joueur2.vie == 0:
        #victoire = True
        gagnant = 1
    print(randomness)
    pygame.display.flip()
#________________________________________________________________________________________________________________________________________
pygame.quit()
sys.exit() 
# en cours : La création de bonus et du systeme de rechargement
# plus tard : création d'une barre de vie ou autre , nouveau Bonus, optimisationn du code
# possibles ajouts : ajout des modes de jeu , nouveaux sprites , sound effect
# Temps de travail : +25h