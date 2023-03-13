import pygame
class Alien(pygame.sprite.Sprite):
    def __init__(self,colour,x,y): #Alien class, loads different animation images, pos
        super().__init__()
        # file_path = './assets/' + colour + '.png'
        path = './assets/aliens/' + colour + '_a.png'
        switchpath = './assets/aliens/' + colour + '_b.png'
        self.base_image = pygame.image.load(path).convert_alpha()
        self.switch_image = pygame.image.load(switchpath).convert_alpha()
        self.death_image = pygame.image.load('./assets/aliens/death.png')
        # self.base_image = pygame.image.load(file_path).convert_alpha()
        self.base_image = pygame.transform.scale(self.base_image, (20,20))
        self.death_image = pygame.transform.scale(self.death_image, (20,20))
        self.switch_image = pygame.transform.scale(self.switch_image, (20,20))
        self.image = self.base_image
        self.pos = pygame.math.Vector2(x,y)
        self.rect = self.image.get_rect(topleft = self.pos)
        self.mask = pygame.mask.from_surface(self.image)
        self.dead = False
    def pureUpdate(self): #Used when normal update is not appropriate
        self.rect.midtop = self.pos.x,self.pos.y
    def update(self, direction):
        self.pos[0] += direction 
        self.rect.midtop = self.pos.x,self.pos.y

class ExtraAlien(pygame.sprite.Sprite):# Extra alien class, also a sprite class. Is a group single
    def __init__(self,direction,leftconstraint,rightconstraint,coopmode = False):
        super().__init__()
        self.base_image = pygame.image.load('./assets/aliens/blueextra_a.png')
        self.base_image = pygame.transform.scale(self.base_image,(50,15))
        self.powerup_image = pygame.image.load('./assets/powerup.png')
        self.powerup_image = pygame.transform.scale(self.powerup_image,(25,25))
        self.image = self.base_image
        self.dead = False

        if direction == "right": #Variables which are dependent on spawn side
            x,y = rightconstraint - self.image.get_width(), 221
            self.direction = -1
        else:
            x,y = leftconstraint + 15, 221
            self.direction =  1

        self.rightconstraint = rightconstraint
        self.leftconstraint = leftconstraint
        if coopmode:
            y = 77
        self.pos = pygame.math.Vector2(x,y)
        self.mask = pygame.mask.from_surface(self.image)
        self.rect = self.image.get_rect(topleft = self.pos)
        self.coopmode = coopmode
    
    def update(self): #Update function
        if not self.dead:
            self.pos.x += self.direction
            self.rect.topleft = (self.pos.x,self.pos.y)
            if self.rect.right >= self.rightconstraint or self.rect.left <= self.leftconstraint:
                self.dead = True
                self.kill()
                return False
        if self.dead: #In case dead
            self.mask = pygame.mask.from_surface(self.image)
            self.pos.y += 1
            self.rect.topleft = (self.pos.x,self.pos.y)
            if not self.coopmode:
                if self.rect.bottom + 10 >= 648:
                    self.kill()
                    return False
            else:
                if self.rect.bottom + 10 >= 612:
                    self.kill()
                    return False