import pygame
import sys
import random

pygame.init()
mixer.init()
#________________________________________________________________________________________________________________________________________
# --- CONSTANTES ---
Ciel = (10,190,210) 
Player1 =(200,0,0) 
Player2 =(0,0,200)
Bullet1 =(100,10,10)
Bullet2 =(10,10,100)
Ground =(0,200,50)

#pygame.mixer.music.load("C:\Users\HP\Documents\ENSEA\Programmation\493918__mrrap4food__lead-up-to-a-fight-music-loop.mp3")
#pygame.mixer.music.set_volume(0.5)
#pygame.mixer.music.play(-1,0.0,5000)
victoire = False
jeux = True
Heal_Box_chance = random.random()
Ammo_Box_chance = random.random()
Bonus_taille_chance = random.random()
Bonus_vitesse_chance = random.random()
Bonus_Area_x = random.random()*1190
Bonus_Area_y = random.random()*590
Frotement = 1
Droit = 1
Gauche = -1
gagnant = 0
J1_size = 1
J2_size = 1
J1_speed = 10
J2_speed = 10
direction_joueur1 = Droit
direction_joueur2 = Gauche
# --- FENÊTRE ---
fenetre = pygame.display.set_mode((1200, 600))
pygame.display.set_caption("Jeu de combat - Street fighter like")
clock = pygame.time.Clock()
#________________________________________________________________________________________________________________________________________
# --- Score ---
class CADRE2(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((525,58))
        self.image.fill((0,0,0))
        self.rect = self.image.get_rect()
        self.rect.x = 315
        self.rect.y = 12.5

class CADRE(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((500,33))
        self.image.fill((0,0,255))
        self.rect = self.image.get_rect()
        self.rect.x = 330
        self.rect.y = 25
        self.Score_Total = 0

class SCORE(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((250,33))
        self.image.fill((255,0,0))
        self.rect = self.image.get_rect()
        self.rect.x = 330
        self.rect.y = 25

    def update_score (self,score):
        Score.image = pygame.Surface((250+score,33))
        

# --- JOUEUR1 --
        
class Joueur1(pygame.sprite.Sprite):
    def __init__(self,Dégats):
        super().__init__()
        self.image = pygame.Surface((50, 75))
        self.image.fill(Player1)
        self.rect = self.image.get_rect()
        self.rect.x = 100
        self.rect.y = 300
        self.vx = 0
        self.vy = 0
        self.death = False
        self.dégat = Dégats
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
            if Cadre.Score_Total - joueur2.dégat >= -249:
                Cadre.Score_Total -= joueur2.dégat
            elif Cadre.Score_Total - joueur2.dégat < -249:
                Cadre.Score_Total = -249
            joueur2.Ball_joueur2_detruit += 1
        
        hits2= pygame.sprite.spritecollide(self, Heal, True)
        if hits2:
            if Cadre.Score_Total + 125 <= 249:
                Cadre.Score_Total += 125
            elif Cadre.Score_Total + 125 > 249:
                Cadre.Score_Total = 249

        hits3= pygame.sprite.spritecollide(self, munition, True)
        if hits3:
            if self.Ball_joueur1 == 0 and self.Ball_joueur1_detruit == 3:
                self.Ball_joueur1 = 3
                self.Ball_joueur1_detruit = 0 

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
    def __init__(self,Dégats):
        super().__init__()
        self.image = pygame.Surface((50, 75))
        self.image.fill(Player2)
        self.rect = self.image.get_rect()
        self.rect.x = 1000
        self.rect.y = 300
        self.vx = 0
        self.vy = 0
        self.death = False
        self.dégat = Dégats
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
            if Cadre.Score_Total + joueur1.dégat <= 249:
                Cadre.Score_Total += joueur1.dégat
            elif Cadre.Score_Total + joueur1.dégat > 249:
                Cadre.Score_Total = 249
            joueur1.Ball_joueur1_detruit += 1

            
        
        hits2= pygame.sprite.spritecollide(self, Heal, True)
        if hits2:
            if Cadre.Score_Total - 125 >= -249:
                Cadre.Score_Total -= 125
            elif Cadre.Score_Total - 125 < -249:
                Cadre.Score_Total = -249


        hits3= pygame.sprite.spritecollide(self, munition, True)
        if hits3:
            if self.Ball_joueur2 == 0 and self.Ball_joueur2_detruit == 3:
                self.Ball_joueur2 = 3
                self.Ball_joueur2_detruit = 0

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

class Bonus_taille(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()
        self.image = pygame.Surface((50,50))
        self.image.fill((0,255,255))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.vy = 0
        self.vx = 0

class Bonus_vitesse(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()
        self.image = pygame.Surface((50,50))
        self.image.fill((255,255,0))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.vy = 0
        self.vx = 0

# --- MAPS ---
class mur_gauche(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((600,600))
        self.image.fill(Ground)
        self.rect = self.image.get_rect()
        self.rect.x = -640
        self.rect.y = 0

    def update_MUR_G(self,balles1,balles2):
        hits = pygame.sprite.spritecollide(self, balles1, True)
        if hits:
            joueur1.Ball_joueur1_detruit += 1
        hits2 = pygame.sprite.spritecollide(self, balles2, True)
        if hits2:
            joueur2.Ball_joueur2_detruit += 1

class mur_droit(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((600,600))
        self.image.fill(Ground)
        self.rect = self.image.get_rect()
        self.rect.x = 1240
        self.rect.y = 0

    def update_MUR_D(self,balles1,balles2):
        hits = pygame.sprite.spritecollide(self, balles1, True)
        if hits:
            joueur1.Ball_joueur1_detruit += 1
        hits2 = pygame.sprite.spritecollide(self, balles2, True)
        if hits2:
            joueur2.Ball_joueur2_detruit += 1

class Sol(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((2000,50))
        self.image.fill(Ground)
        self.rect = self.image.get_rect()
        self.rect.x = 0
        self.rect.y = 575

class Platforme1(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((500,50))
        self.image.fill(Ground)
        self.rect = self.image.get_rect()
        self.rect.x = 330
        self.rect.y = 395

class Platforme2(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((200,50))
        self.image.fill(Ground)
        self.rect = self.image.get_rect()
        self.rect.x = 0
        self.rect.y = 220

class Platforme3(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((200,50))
        self.image.fill(Ground)
        self.rect = self.image.get_rect()
        self.rect.x = 1000
        self.rect.y = 220
#________________________________________________________________________________________________________________________________________
# --- CRÉATION DES ÉLÉMENTS ---
toutes_les_sprites = pygame.sprite.Group()
Balles_joueur1 = pygame.sprite.Group()
Balles_joueur2 = pygame.sprite.Group()
Balles = pygame.sprite.Group()
ground = pygame.sprite.Group()
Heal = pygame.sprite.Group()
Reload = pygame.sprite.Group()
Bonus_T = pygame.sprite.Group()
Bonus_V = pygame.sprite.Group()
J1 = pygame.sprite.Group()
J2 = pygame.sprite.Group()
score = pygame.sprite.Group()
joueur1 = Joueur1(20)
joueur2 = Joueur2(20)
Cadre = CADRE()
Cadre2 = CADRE2()
Score = SCORE()
sol = Sol()
platforme1 = Platforme1()
platforme2 = Platforme2()
platforme3 = Platforme3()
Mur_gauche = mur_gauche()
Mur_droit = mur_droit()
ball1 = Ball1_1(joueur1.rect.x,joueur1.rect.y,J1_size)
ball2 = Ball1_2(joueur1.rect.x,joueur1.rect.y,J1_size)
ball3 = Ball1_3(joueur1.rect.x,joueur1.rect.y,J1_size)
ball4 = Ball2_1(joueur2.rect.x,joueur2.rect.y,J2_size)
ball5 = Ball2_2(joueur2.rect.x,joueur2.rect.y,J2_size)
ball6 = Ball2_3(joueur2.rect.x,joueur2.rect.y,J2_size)
toutes_les_sprites.add(joueur1,joueur2,Mur_gauche,Mur_droit)
score.add(Cadre2,Cadre,Score)
ground.add(sol,Mur_droit,Mur_gauche,platforme1,platforme2,platforme3)
J1.add(joueur1,Mur_droit,Mur_gauche)
J2.add(joueur2,Mur_droit,Mur_gauche)
# --- JEUX ---
while jeux == True:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            jeux = False
        # --- ACTIONS RAPIDES ---    
        #-Saut & Chute    
        if event.type == pygame.KEYDOWN:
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
            #-Bouton de réinisialisation de munitions : Attention a utiliser seulement en cas de bug ex: le joueur ne peut plus tirer.
            if event.key == pygame.K_t and joueur1.Ball_joueur1 + joueur1.Ball_joueur1_detruit != 3:
                joueur1.Ball_joueur1 = 0
                joueur1.Ball_joueur1_detruit = 3
            if event.key == pygame.K_l and joueur2.Ball_joueur2 + joueur2.Ball_joueur2_detruit != 3:
                joueur2.Ball_joueur2 = 0
                joueur2.Ball_joueur2_detruit = 3

    # --- ACTION SUSPENDUES ---
    # --- Frotement ---
    if joueur1.vx < 0:
        joueur1.vx += Frotement
    elif joueur1.vx > 0:
        joueur1.vx -= Frotement
    if joueur2.vx < 0:
        joueur2.vx += Frotement
    elif joueur2.vx > 0:
        joueur2.vx -= Frotement
    #-Droite & Gauche
    touches = pygame.key.get_pressed()
    if touches[pygame.K_q]:
        joueur1.vx = -10
    if touches[pygame.K_d]:
        joueur1.vx = 10
    if touches[pygame.K_LEFT]:
        joueur2.vx = -10
    if touches[pygame.K_RIGHT]:
        joueur2.vx = 10
    #-Systéme de suivie des Balles
    if joueur1.rect.x < joueur2.rect.x :
        direction_joueur1 = Droit
        direction_joueur2 = Gauche
    else:
        direction_joueur1 = Gauche
        direction_joueur2 = Droit

    if victoire == False:
        #-Condition de Victoire
        if Cadre.Score_Total == 249:
            victoire = True
            gagnant = 1
        elif Cadre.Score_Total == -249:
            victoire = True
            gagnant = 2
        #-Code Source
        joueur1.updateJ1(ground,Balles_joueur2,Heal,Reload)
        joueur2.updateJ2(ground,Balles_joueur1,Heal,Reload)
        ball1.update1(J1_speed,direction_joueur1,J2)
        ball2.update2(J1_speed,direction_joueur1,J2)
        ball3.update3(J1_speed,direction_joueur1,J2)
        ball4.update4(J2_speed,direction_joueur2,J1)
        ball5.update5(J2_speed,direction_joueur2,J1)
        ball6.update6(J2_speed,direction_joueur2,J1)
        Mur_droit.update_MUR_D(Balles_joueur1,Balles_joueur2)
        Mur_gauche.update_MUR_G(Balles_joueur1,Balles_joueur2)
        Score.update_score(Cadre.Score_Total)
        #-Affichage
        Score.image.fill((255,0,0))
        Cadre.image.fill((0,0,255))
        fenetre.fill(Ciel)
        for sprite in toutes_les_sprites:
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
        for sprite in Bonus_T:
            rect_decal = sprite.rect.move(0,0)
            fenetre.blit(sprite.image, rect_decal)
        for sprite in Bonus_V:
            rect_decal = sprite.rect.move(0,0)
            fenetre.blit(sprite.image, rect_decal)
        for sprite in Balles_joueur1:
            rect_decal = sprite.rect.move(0,0)
            fenetre.blit(sprite.image, rect_decal)
        for sprite in Balles_joueur2:
            rect_decal = sprite.rect.move(0,0)
            fenetre.blit(sprite.image, rect_decal)
        for sprite in score:
            rect_decal = sprite.rect.move(0,0)
            fenetre.blit(sprite.image, rect_decal)
        #-Systéme de téléportation
        if joueur1.rect.x > 1180:
            joueur1.rect.x = -20
        elif joueur1.rect.x < -30:
            joueur1.rect.x = 1170
        elif joueur2.rect.x > 1180:
            joueur2.rect.x = -20
        elif joueur2.rect.x < -30:
            joueur2.rect.x = 1170
        #-Apparition des Bonus
        Heal_Box_chance = random.random()
        Ammo_Box_chance = random.random()
        Bonus_taille_chance = random.random()
        Bonus_vitesse_chance = random.random()
        Bonus_Area_x = random.random()*1170
        Bonus_Area_y = random.random()*550
        Boite_de_soin = boite_de_soin(Bonus_Area_x,Bonus_Area_y)
        Boite_à_munition = boite_à_munition(Bonus_Area_x,Bonus_Area_y)
        bonust = Bonus_taille(Bonus_Area_x,Bonus_Area_y)
        bonusv = Bonus_vitesse(Bonus_Area_x,Bonus_Area_y)
        if Heal_Box_chance < 0.0005:
            Heal.add(Boite_de_soin)
        elif Ammo_Box_chance < 0.005:
            Reload.add(Boite_à_munition)
        elif Bonus_taille_chance < 0.001:
            Bonus_T.add(bonust)
        elif Bonus_vitesse_chance < 0.001:
            Bonus_V.add(bonusv)
    # --- Ecran de Victoire ---
    elif victoire == True:
        if gagnant == 1:
            fenetre.fill((255,0,0))
            pygame.display.flip()
            pygame.time.wait(5000)
            break
        if gagnant == 2:
            fenetre.fill((0,0,255))
            pygame.display.flip()
            pygame.time.wait(5000)
            break
    # --- Fin du Code ---
    pygame.display.flip()
pygame.quit()
#________________________________________________________________________________________________________________________________________
#Note:
# Rage est un jeu Arcade qui se joue à 2 en PVP ,entierement crée par Missie Yohann et où le but est de vaincre son adversaire avec skil
# précision et rapidité. Chac joueur posséde 3 ball et 3 ball seulement qui suive la direction x de lenemie (car je ne savais pas comment
# en créé plus) et donc doive usliser leurs reflection pour pouvoir toucher l'autre. Non seulement sa mais des bonus spawns de maniére 
# aléatoire sur le champs e bataille pour apporter un aspect imprévisible au jeu. Merci d'avoir lue cette note et bon jeu.

# Note2: 
# Malgré mas effort un bug reste toujours présent et qui peut empecher le joueur viser de tirer ou de recharger corectement.
# Le bug apparait souvent lorsqu'un joueur cour et tir en même temps et que les balles touche la fin de l'écran ou le deuxieme joueur en
# même temps. Dans ce cas la valeur Ball_détruit du joueur est mit à 1 et non 3 (le jeu considére qu'une seule balle a été tiré).
# pour y remédier une touche de réinitialisation a été crée se qui met la valeur Ball_détruit à 3 (dans ce cas le joueur ne peut tirer que
# si il a recharger). 

#Control : joueur1-  Droit= Q Gauche= D Bas= S Saut= Z Tir= R Réinitialisation de balles = T
#          joueur2-  Droit= fleche droit Gauche= fleche gauche Bas= fleche bas Saut= fleche haut Tir= M et Réinitialisation de balles = L
#________________________________________________________________________________________________________________________________________
# plus tard : nouveau Bonus, optimisationn du code, amélioration de l'interface
# possibles ajouts : ajout des modes de jeu , nouveaux sprites , sound effect, musique
# Temps de travail : +35h
