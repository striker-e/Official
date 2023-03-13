import pygame
from gamescreen import GameScreen
from laser import Laser
import math
import time
class Player(pygame.sprite.Sprite):
    def __init__(self,pos,colour,keys = None): #Initialisations, key sets and other key variables set.
        super().__init__()
        self.keys = keys
        if colour == "red":
            self.base_image = pygame.image.load('./assets/edited_blue_ship.png')
            self.base_image = pygame.transform.scale(self.base_image,(30,30))
        else:
            self.base_image = pygame.image.load('./assets/blue_ship.png')
            self.base_image = pygame.transform.scale(self.base_image, (30,30))
        self.image = self.base_image
        self.death_images = [pygame.image.load('./assets/playerdeath/death_image01.png'),pygame.image.load('./assets/playerdeath/death_image02.png'),pygame.image.load('./assets/playerdeath/death_image03.png')]
        for i in range(len(self.death_images)):
            self.death_images[i] = pygame.transform.scale(self.death_images[i],(30,30))
        self.width = 1280
        self.height = 720
        self.speed = 5
        self.ready = True
        self.lasertime = 0
        self.dir= 0 
        self.cooldown = 600
        self.laserangle = 0
        self.lasers = pygame.sprite.Group()
        self.position = pygame.math.Vector2(pos)
        self.rect = self.base_image.get_rect(midbottom = self.position)
        self.create_mask()
        self.ok = False
        self.specialLaser = []
    def create_mask(self):
        self.mask = pygame.mask.from_surface(self.image)
    def get_input(self,powerup): #Key inputs
        keys = pygame.key.get_pressed()
        if keys[self.keys[0]]:
            self.position.x += self.speed
        elif keys[self.keys[1]]:
            self.position.x -= self.speed
        elif keys[self.keys[2]]:
            self.turnright()
        elif keys[self.keys[3]]:
            self.turnleft()
        elif keys[self.keys[4]] and self.ready:
            self.shoot(self.ok)
            self.ready = False
            self.lasertime = pygame.time.get_ticks()
        if keys[self.keys[5]] and powerup:
            self.ok = True
    def charge(self): #Timers for the lasers
        if not self.ready:
            current_time = pygame.time.get_ticks()
            if current_time - self.lasertime >= self.cooldown:
                self.ready = True
    def turnleft(self): #Rotation functions below.
        oldcenter = self.rect.center
        if self.dir <= 90:
            self.dir += 1
        self.image = pygame.transform.rotate(self.base_image, self.dir)
        self.rect = self.image.get_rect()
        self.rect.center = oldcenter
        self.position = pygame.Vector2(self.rect.midbottom)
        self.laserangle = self.dir
    def turnright(self):
        oldcenter = self.rect.center
        if self.dir >= -90:
            self.dir -= 1
        self.image = pygame.transform.rotate(self.base_image, self.dir)
        self.rect = self.image.get_rect()
        self.rect.center = oldcenter
        self.position = pygame.Vector2(self.rect.midbottom)
        self.laserangle = self.dir
    def alignment(self): #Use circle mathematics to get the spawnpoint of the laser to the tip
        center = pygame.Vector2()
        radius = (self.base_image.get_height() - 5)/2
        center.x,center.y = self.rect.center 
        self.spawnpoint = (center.x + (math.cos(((self.dir*-1) -90)/180 * math.pi) * radius),center.y + (math.sin(((self.dir*-1) -90)/180 * math.pi) * radius))
        self.checker = int(self.spawnpoint[0]),int(self.spawnpoint[1])
    def shoot(self,powerup = False): #Shoot function using spawnpoint and any special lasers are added to array
        laser = Laser(self.laserangle,3,self.spawnpoint)
        self.lasers.add(laser)
        if powerup:
            self.specialLaser.append(laser)
        self.lasers.update()
    def restrictmovement(self,leftconstraint,rightconstraint): #Restrict player movement.
        if self.rect.right > rightconstraint:
            self.rect.right = rightconstraint
            self.position = pygame.Vector2(self.rect.midbottom)
        elif self.rect.left < leftconstraint:
            self.rect.left = leftconstraint
            self.position = pygame.Vector2(self.rect.midbottom)
    def update(self,leftconstraint,rightconstraint,powerup): #player or sprite update function, called every gameloop
        self.alignment()
        self.get_input(powerup)
        self.rect.midbottom = (self.position.x, self.position.y)
        self.restrictmovement(leftconstraint,rightconstraint)
        self.charge()
        self.lasers.update()
        self.mask = pygame.mask.from_surface(self.image)