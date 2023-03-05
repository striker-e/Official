import pygame
from text import Text
class Menu:
    menuoptions = ["Solo Mode", "Coop","Options"]
    # "Log In",
    adjust = 30
    def __init__(self,width,height,screen):
        self.screen = screen
        self.width = width
        self.height = height
        self.colourstates = ["white","red"]
        self.index = 0
        self.one = 1
        self.two = 0
        self.three = 0
        self.four = 0
        self.font = pygame.font.Font('assets/font.TTF', 32)
    def draw(self):
        # xval = 100
        # solomode = Text(self.menuoptions[0],(xval,50),self.screen,self.colourstates[self.one])
        # solomode.draw()
        # coopmode = Text(self.menuoptions[1],(xval,100),self.screen,self.colourstates[self.two])
        # coopmode.draw()
        # onlinemode = Text(self.menuoptions[2],(xval,150),self.screen,self.colourstates[self.three])
        # onlinemode.draw()
        # options = Text(self.menuoptions[3],(xval,200),self.screen,self.colourstates[self.four])
        # options.draw()
        self.solomode = self.font.render(self.menuoptions[0],True,self.colourstates[self.one])
        self.solomoderect = self.solomode.get_rect()
        self.solomoderect.midleft = (50, 50)
        self.screen.blit(self.solomode, self.solomoderect)
        self.coopmode = self.font.render(self.menuoptions[1],True,self.colourstates[self.two])
        self.coopmoderect = self.coopmode.get_rect()
        self.coopmoderect.midleft = (50, 100)
        self.screen.blit(self.coopmode, self.coopmoderect)
        # self.loginmode = self.font.render(self.menuoptions[2],True, self.colourstates[self.three])
        # self.loginmoderect = self.loginmode.get_rect()
        # self.loginmoderect.midleft = (50,150)
        # self.screen.blit(self.loginmode, self.loginmoderect)
        self.option = self.font.render(self.menuoptions[2],True,self.colourstates[self.three])
        self.optionrect = self.option.get_rect()
        self.optionrect.midleft = (50, 200)
        self.screen.blit(self.option, self.optionrect)
    def manager(self):
        pass
    #For 3 Options: 
    def change(self,value: bool):
        def assign():
            match self.index:
                case 0:
                    self.one,self.two,self.three = 1,0,0
                case 1:
                    self.one,self.two,self.three = 0,1,0
                case 2:
                    self.one,self.two,self.three = 0,0,1
        if value:
            if self.index < 2:
                self.index += 1
            assign()
        else:
            if self.index > 0:
                self.index -= 1
            assign()
            
    # def change(self, value: bool):
    #     def assign():
    #         match self.index:
    #                 case 0:
    #                     self.one,self.two,self.three,self.four = 1,0,0,0
    #                 case 1:
    #                     self.one,self.two,self.three,self.four = 0,1,0,0
    #                 # case 2:
    #                 #     self.one,self.two,self.three,self.four = 0,0,1,0
    #                 case 2:
    #                     self.one,self.two,self.three,self.four = 0,0,0,1    
    #     if value:
    #         if self.index != 3:
    #             self.index += 1
    #             if self.index > 3:
    #                 self.index == 3
    #             assign()
    #         else:
    #             self.one,self.two,self.three,self.four = 0,0,0,1
    #     elif not value:
    #         if self.index != 0:
    #             self.index -= 1
    #             if self.index < 1:
    #                 self.index == 0
    #             assign()
    #         else:
    #             self.one,self.two,self.three,self.four = 1,0,0,0
