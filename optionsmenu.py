import pygame
from text import Text
from gameover import GameOver
class OptionsMenu():
    def __init__(self,screen,width,height):
        self.screen = screen
        self.width = width
        self.height = height
        self.onestate = False
        self.aids_base_image = pygame.image.load("assets/instructions.PNG")
        self.aids_base_image = pygame.transform.scale(self.aids_base_image,(0.7 * self.width,0.70*self.height))
    def draw(self):
        aids_image_rect = self.aids_base_image.get_rect(midleft= (0,self.height * 0.50))
        if not self.onestate:
            colour = "white"
        elif self.onestate:
            colour = "red"
        self.screen.fill("black")
        guidancetext = Text("Controls Shown Below",(self.width/3,self.height * 0.05),self.screen,"white")
        guidancetext.draw()
        deletehighscores = Text("Delete Highscores",(self.width/2,self.height * 0.95),self.screen,colour)
        deletehighscores.draw()
        self.screen.blit(self.aids_base_image,aids_image_rect)
        # controlsimage = pygame.image.load('assets/controls.png')
        # controlsimagerect = controlsimage.get_rect(center = (self.width/3, self.height * 0.25))
        # self.screen.blit(controlsimage,controlsimagerect)

