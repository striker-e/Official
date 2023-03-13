import pygame
from text import Text
class GameScreen:
    def __init__(self,screen,width,height,option=0):
        self.screen = screen #Basic variable definitions to be used
        self.width = width
        self.height = height
        self.score = 0  
        self.font = pygame.font.Font('assets/font.TTF', 32) #Loading lives and scores
        self.life = pygame.image.load('assets/life.png')
        self.life = pygame.transform.scale(self.life,(40,40))
        self.left = self.width * 0.33
        self.top = self.height * 0.30
        self.gamewindowwidth = self.width * 0.35
        self.gamewindowheight = self.height * 0.60
        self.lives = 3
        if option: #Widths and heights in case of coop mode, different params
            self.top = self.height * 0.10
            self.gamewindowwidth = self.width * 0.85
            self.gamewindowheight = self.height * 0.75
            self.left = self.width * 0.08
        self.gamewindow = pygame.Rect(self.left,self.top,self.gamewindowwidth,self.gamewindowheight) #Actual gamewindow definition
        self.rect = self.gamewindow
        self.mask = pygame.mask.Mask(self.gamewindow.size, True)
        self.xvalues = [self.width * 0.75,self.width * 0.80, self.width * 0.85]
        self.powerupobtained = False
        self.option = option
    def draw(self): #Drawing all the changes to scores and lives.
        self.gamewindow = pygame.Rect(self.left,self.top,self.gamewindowwidth,self.gamewindowheight)
        self.gamewindow = pygame.draw.rect(self.screen,"white",self.gamewindow,2)
        scoredisplay = self.font.render(f"Score {self.score}",True,"white")
        scorerect = scoredisplay.get_rect()
        scorerect.midleft = (20,50)
        self.screen.blit(scoredisplay,scorerect)  
        for i in range(self.lives):
            self.screen.blit(self.life,(self.xvalues[i],self.height * 0.03))
        if self.powerupobtained:
            if not self.option:
                position = (self.width * 0.85,self.height * 0.50)
            else:
                position = (self.width * 0.50,self.height * 0.95)
            powerupText = Text("Power Up Obtained",(position),self.screen,"blue")
            powerupText.draw()