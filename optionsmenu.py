import pygame
from text import Text
from gameover import GameOver
class OptionsMenu():
    def __init__(self,screen,width,height):
        self.screen = screen
        self.width = width
        self.height = height
        self.onestate = False
        self.solo_mode_image = pygame.image.load('assets/SOLOMODE.png')
        self.aids_base_image = pygame.image.load("assets/instructions.PNG")
        self.solo_mode_image = pygame.transform.scale(self.solo_mode_image,(0.65 * self.width,0.70*self.height))
        self.aids_base_image = pygame.transform.scale(self.aids_base_image,(0.65 * self.width,0.70*self.height))
        self.image = self.aids_base_image
        self.aids = True
        self.twostate = True
    def clear_screen(self):
        self.screen.fill("black")
    def draw(self,list):
        aids_image_rect = self.aids_base_image.get_rect(midleft= (0,self.height * 0.50))
        if not self.onestate:
            colour = "white"
        else:
            colour = "red"
        if self.twostate:
            scolour = "red"
        else:
            scolour = "white"
        self.clear_screen() #[score:username\n,score:username\n]
        yvalues = [self.height * 0.30,self.height * 0.40,self.height*0.50,self.height*0.60,self.height*0.70]
        highscore = Text("Highscores Below",(self.width * 0.85,self.height * 0.20),self.screen,"red",1,24)
        highscore.draw()
        for i in range(len(list)):
            text = Text(list[i].split(":")[0] + " " + (list[i].split(":")[1]).split("\n")[0],(self.width* 0.87,yvalues[i]),self.screen,"blue",1,32,True)
            text.draw()
        guidancetext = Text("Controls Shown Below",(self.width/3,self.height * 0.05),self.screen,"white")
        guidancetext.draw()
        deletehighscores = Text("Delete Highscores",(self.width/2,self.height * 0.95),self.screen,colour)
        deletehighscores.draw()
        self.screen.blit(self.image,aids_image_rect)
        switchcontrols = Text('Switch Control Aid',(self.width/3,self.height * 0.10),self.screen,scolour)
        switchcontrols.draw()
        # controlsimage = pygame.image.load('assets/controls.png')
        # controlsimagerect = controlsimage.get_rect(center = (self.width/3, self.height * 0.25))
        # self.screen.blit(controlsimage,controlsimagerect)

