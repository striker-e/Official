import pygame, sys
from menu import Menu
from gamescreen import GameScreen
from player import Player
from alien import Alien,ExtraAlien
from laser import Laser, AlienLaser
from pausemenu import PauseMenu
from gameover import GameOver
from optionsmenu import OptionsMenu
from text import Text
import random
from pygame.sprite import collide_mask
import time
class Game:
    #Game Class Constructor,Creates Gamescreen with the initial resolution and positions it correctly, creates only one player object. Creates aliens once.
    def __init__(self,width,height,screen,option = False):
        #Defines basic keys,inner game objects.
        self.option = option
        self.screen = screen
        self.width = width
        self.height = height
        self.gamescreen = GameScreen(displayscreen, self.width, self.height)
        self.gameover = GameOver(self.screen,self.width,self.height)
        self.pos = self.gamescreen.gamewindow.midbottom
        self.normalkeys = [pygame.K_RIGHT,pygame.K_LEFT,pygame.K_UP,pygame.K_DOWN,pygame.K_SPACE,pygame.K_RCTRL]
        self.player1keys = [pygame.K_d,pygame.K_a,pygame.K_w,pygame.K_s,pygame.K_SPACE,pygame.K_LCTRL]
        self.player2keys = [pygame.K_RIGHT,pygame.K_LEFT,pygame.K_UP,pygame.K_DOWN,pygame.K_RSHIFT,pygame.K_RCTRL]
        
        self.aliens = pygame.sprite.Group() #Sprite group for aliens.

        if self.option: #In case of coopmode,different parameters
            self.gamescreen = GameScreen(displayscreen,self.width,self.height,1)
            self.pos = self.gamescreen.gamewindow.midbottom
            self.playersprite2 = Player((self.pos[0] + 100,self.pos[1]),"red",self.player2keys)
            self.player2 = pygame.sprite.GroupSingle(self.playersprite2)
            self.playersprite = Player(self.pos,"blue",self.player1keys)
            self.player = pygame.sprite.GroupSingle(self.playersprite)
            self.aliencreation(rows = 9,cols=30)
            self.time = 250
            self.timer = pygame.time.set_timer(alaser,self.time)

        elif not self.option: #Normal mode parameters.
            self.playersprite = Player(self.pos,"blue",self.normalkeys)
            self.player = pygame.sprite.GroupSingle(self.playersprite)
            self.time = 400
            self.timer = pygame.time.set_timer(alaser,self.time)
            self.aliencreation(rows = 7, cols = 10)
            
        self.alien_direction = 5 #Alien information
        self.alien_lasers = pygame.sprite.Group()
        self.all_aliens = self.aliens.sprites()
        self.switch = False
        
        self.ani_time = 0 #Timer information
        self.currenttime = 0
        self.elapsedtime = 1.1
        self.timecalculated = False
        self.pause = False
        self.requiredtime = 0.7
        #Animation for aliens.
        self.alientimes = []
        self.alienstoremove = []
        self.timesincedeath = 0
        self.killed = False
        self.dead = False
        self.dead2 = False
        self.playerdeathcalculated = False
        self.playercount = 0
        self.playertime = 0.3
        #Extra alien information.
        self.extra = None 
        self.extratimer = 0
        self.extracalculated = False
        self.lastdirection = "left"
        self.poweruptimer = 0
        self.powercalculated = False

        self.moved = False

    def aliencreation(self, cols, rows): #Creates aliens row by row, with spacing relative to gamescreen's left border.
        x_dist = 30
        y_dist = 30
        for row_index, row in enumerate(range(rows)):
            for col_index, col in enumerate(range(cols)):
                x = col_index * x_dist + self.gamescreen.gamewindow.left + 10
                y = row_index * y_dist + self.gamescreen.gamewindow.top + 25
                if row_index == 0: #Changes alien sprites depending on rows.
                    alien_sprite = Alien('blue01', x, y)
                elif row_index == 1:
                    alien_sprite = Alien('green01',x,y)
                elif row_index == 2:
                    alien_sprite = Alien('blue02',x,y)
                elif row_index == 3:
                    alien_sprite = Alien('green02',x,y)
                elif row_index == 4:
                    alien_sprite = Alien('blue03',x,y)
                elif row_index == 5:
                    alien_sprite = Alien('green03',x,y)
                else:
                    alien_sprite = Alien('blue02',x,y)
                self.aliens.add(alien_sprite)
    
    def spawnExtra(self): #Spawn extra.
        if not self.extracalculated:
            self.extratimer = time.time()
            self.extracalculated = True
        if (self.extra == None or not self.extra) and not self.gamescreen.powerupobtained:
            if time.time() - self.extratimer > 20:
                if random.randint(1,8) == 2:
                    #spawn extra 
                    if self.lastdirection == "left":
                        self.lastdirection = "right"
                    elif self.lastdirection == "right":
                        self.lastdirection = "left"
                    alien_extra= ExtraAlien(self.lastdirection,self.gamescreen.gamewindow.left,self.gamescreen.gamewindow.right,self.option)
                    self.extra = pygame.sprite.GroupSingle(alien_extra)


    def alienMoveAway(self,direction): #Move all the aliens away from the walls.
        for alien in self.all_aliens:
            if direction:
                alien.pos.x += 10
            else:
                alien.pos.x -= 10
            alien.pureUpdate()

    def aliencheckpos(self, leftconstraint, rightconstraint): 
        inside = True 
        for alien in self.all_aliens:
            if alien.rect.right  >= rightconstraint: #Checks if all aliens are inside gamebox, if they aren't, moved down once and only allowed to move down once clear of edges
                inside = False
                if not self.moved:
                    self.alien_direction *= -1
                    self.alien_move_down(10)
                    self.moved = True
                    self.alienMoveAway(False)
                #self.alien_direction -= 0.01
                #self.alienMoveAway(False)
                break
            elif alien.rect.left <= leftconstraint:
                inside = False
                if not self.moved:
                    self.alien_direction *= -1
                    self.alien_move_down(10)
                    self.moved = True
                #self.alien_direction += 0.01
                    self.alienMoveAway(True)
                break
        if inside:
            self.moved = False
            # if inside:
            #     self.moved = True
    def alien_move_down(self, distance): #Moves aliens down.
        if self.aliens:
            for alien in self.aliens.sprites(): 
                alien.pos[1] += distance
    def alien_shoot(self): #Aliens shoot lasers
        if self.aliens.sprites():
            random_alien = random.choice(self.aliens.sprites())
            laser_sprite = AlienLaser(random_alien.rect.center, height)
            self.alien_lasers.add(laser_sprite)
    def extraCollisionDetection(self,laser):    #Uses pygame masks for pixel perfect collision detection, calculates offset between and uses this to see if masks overlap
        laser_mask = laser.mask
        alien_mask = self.extra.sprite.mask
        alien = self.extra.sprite
        offset = ((int(alien.rect.x - laser.rect.x), int(alien.rect.y - laser.rect.y)))
        overlap_area = laser_mask.overlap_area(alien_mask,offset)
        if overlap_area and not alien.dead:
            alien.image = alien.powerup_image
            alien.dead = True
            self.gamescreen.score += 200
    def extraCollisionPlayer(self): #Again pygame masks for collision detection.
        if pygame.sprite.collide_mask(self.extra.sprite,self.player.sprite) or (self.option and pygame.sprite.collide_mask(self.extra.sprite,self.player2.sprite)):
            self.extra.sprite.kill()
            self.gamescreen.powerupobtained = True

    def generalCollision(self,laser): #Function for general collision detection within the game, eg laser and aliens.

        for alien in self.aliens:
            laser_mask = laser.mask
            alien_mask = alien.mask
            offset = (round(alien.rect.x - laser.rect.x), round(alien.rect.y - laser.rect.y))
            overlap_area = laser_mask.overlap_area(alien_mask, offset)
            if overlap_area and not alien.dead:
                alien.image = alien.death_image
                alien.switch_image = alien.death_image
                alien.base_image = alien.death_image
                self.alientimes.append([time.time(),self.all_aliens.index(alien)])
                self.killed = True
                alien.dead = True
                                #alien.kill()
                if self.option:
                    if laser not in self.player2.sprite.specialLaser and laser not in self.player.sprite.specialLaser:
                        laser.kill()
                    if len(self.all_aliens) > 60 and self.requiredtime > 0.12:
                        self.requiredtime -= 0.003
                        print(self.requiredtime)
                    elif self.requiredtime > 0.07:
                        self.requiredtime -= 0.0001

                else:
                    if laser not in self.player.sprite.specialLaser: #If not a special laser, kill it.
                        laser.kill()
                    if len(self.all_aliens) < 15: #Reduces rate of change of time between animations the less aliens there are.
                        self.requiredtime -= 0.007
                    else:
                        self.requiredtime -= 0.01


                self.gamescreen.score += 20

    def collisiondetection(self): #Checks each laser collision and if it is not inside the edges
        for laser in self.player.sprite.lasers:
            if not self.gamescreen.gamewindow.contains(laser.rect):
                laser.kill()
                if laser in self.player.sprite.specialLaser:
                    self.player.sprite.specialLaser.remove(laser)
            if self.aliens:
                self.generalCollision(laser)

            if self.extra != None and self.extra:     #Extra collision detection between each player laser
                self.extraCollisionDetection(laser)   
         
        if self.extra != None and self.extra: #Checks collision deetection between player and extra
            self.extraCollisionPlayer() 

        for alien in self.aliens:  #Checks if just about touching player, could use pygame masks but bit inefficient so used a simple inequality instead.
            if not self.option and alien.pos.y >= 605 and not alien.dead:
                alien.kill()
                self.player.sprite.kill()
                self.gameover.val = 2
                self.gameend()
                return
            elif self.option and alien.pos.y >= 582 and not alien.dead:
                alien.kill()
                self.player.sprite.kill()
                if self.option:
                    self.player2.sprite.kill()
                self.gameover.val = 2
                self.gameend()
                return
            
        if self.option: #Pretty much the same collision checks for co-op mode, looks inefficient but just a different for loop for player 2's lasers
            for laser in self.player2.sprite.lasers:
                if not self.gamescreen.gamewindow.contains(laser.rect):
                    laser.kill()
                    if laser in self.player2.sprite.specialLaser:
                        self.player2.sprite.specialLaser.remove(laser)
                if self.aliens:
                    self.generalCollision(laser)

                if self.extra != None and self.extra:    
                    self.extraCollisionDetection(laser)

        if not self.aliens: #Respawning system, resets important counters and variables, kills all player lasers 
            self.timer = None
            self.alien_direction += 1
            self.requiredtime = 0.7

            if self.option: #Alien regeneration in case of coop mode.
                self.time -= 20
                self.timer=pygame.time.set_timer(alaser,self.time)
                self.aliencreation(rows = 9,cols = 30)
                for laser in self.player2.sprite.lasers:
                    laser.kill()

            elif not self.option: #Alien regeneration for normal mode.
                self.time -= 10
                self.timer = pygame.time.set_timer(alaser,self.time)
                self.aliencreation(rows = 7,cols = 10)

            for laser in self.player.sprite.lasers:
                    laser.kill()

            self.alien_lasers = pygame.sprite.Group() #Redefining groups.
            self.all_aliens = self.aliens.sprites()
        
        for alienlaser in self.alien_lasers: #Alien laser collision detection between both players and window.

            if not self.gamescreen.gamewindow.contains(alienlaser.rect): #Destroying lasers when not inside box.
                alienlaser.kill()
            if pygame.sprite.collide_mask(alienlaser,self.player.sprite): #Laser and player collision detection
                alienlaser.kill()
                self.gamescreen.lives -= 1
                self.dead = True
                if self.gamescreen.lives == 0:
                    self.player.sprite.kill()
                    self.gameover.val = False
                    self.gameend()
                    return 
            elif self.option and pygame.sprite.collide_mask(alienlaser,self.player2.sprite):
                alienlaser.kill()
                self.gamescreen.lives -= 1
                self.dead2 = True
                if self.gamescreen.lives == 0:
                    self.player2.sprite.kill()
                    self.gameover.val =True
                    self.gameend()
                    return 

            #Draw sprite masks for debugging
            # alienlaser_mask = pygame.mask.from_surface(alienlaser.image)
            # self.gamescreen.screen.blit(alienlaser_mask.to_surface(), alienlaser.rect)
            # self.gamescreen.screen.blit(self.player.sprite.mask.to_surface(), self.player.sprite.rect)
    def removeAliens(self): #Remove alien animations
        for item in self.alientimes:
            deathtime = item[0]
            index = item[1]
            if time.time() - deathtime > 0.5:
                self.all_aliens[index].kill()
                self.alientimes.remove(item)

    def gameend(self): #Game end flags are set.

        self.gameover.draw(self.gamescreen.score)
        global gameoverstate 
        gameoverstate = True
        global running
        running = False
        global coopmode
        coopmode = False
        global value

    def alienAnimate(self):# Animate aliens
        
        for alien in self.all_aliens:
            if not self.switch:
                alien.image = alien.switch_image 
            else:
                alien.image = alien.base_image
        self.switch = not self.switch
    
    def playerDeathAnimation(self): #Animate player death
        if not self.playerdeathcalculated:
            self.playerdeathtime = time.time()
            self.playerdeathcalculated = True
        if (time.time() - self.playerdeathtime) > self.playertime  and self.playercount < 3:
            if self.dead:
                self.player.sprite.image = self.player.sprite.death_images[self.playercount]
            elif self.dead2:
                self.player2.sprite.image = self.player2.sprite.death_images[self.playercount]
            self.playercount += 1
            self.playertime += 0.3
        if self.playercount == 3: #Redefining killed player and reset positions, kill all lasers
            
            if self.dead:
                self.player.sprite.kill()

                self.dead = False

                if not self.option:
                    self.playersprite = Player(self.pos,"blue",self.normalkeys)
                else:
                    self.playersprite = Player(self.pos,"blue",self.player1keys)
                self.player = pygame.sprite.GroupSingle(self.playersprite)
                if self.option:
                    self.player2.sprite.position.x,self.player2.sprite.position.y = self.pos[0],self.pos[1]
                    self.player2.sprite.rect.midbottom = self.player2.sprite.position
            
            elif self.dead2:

                self.player2.sprite.kill()
                self.dead2 = False

                self.playersprite2 = Player((self.pos[0] + 100,self.pos[1]),"red",self.player2keys)
                self.player2 = pygame.sprite.GroupSingle(self.playersprite2)
                self.player.sprite.position.x,self.player.sprite.position.y = self.pos[0] ,self.pos[1]
                self.player.sprite.rect.midbottom = self.player.sprite.position

            self.playerdeathcalculated = False
            self.playercount = 0
            self.playerdeathtime = 0
            self.playertime = 0.5

    def run(self): #Run Object, player,alien each update using each of the sprite update and draw functions.
        if running:
            if self.timecalculated:
                self.elapsedtime = time.time() - self.ani_time
            if not self.dead and not self.dead2:
                self.player.update(self.gamescreen.gamewindow.left,self.gamescreen.gamewindow.right,self.gamescreen.powerupobtained)
                if self.option:
                    self.player2.update(self.gamescreen.gamewindow.left,self.gamescreen.gamewindow.right,self.gamescreen.powerupobtained)
        
            
            if self.player.sprite.ok or (self.option and self.player2.sprite.ok):
                self.player.sprite.ok = True
                if self.option:
                    self.player2.sprite.ok = True
                if not self.powercalculated:
                    self.poweruptimer = time.time()
                    self.powercalculated = True

            if (time.time() - self.poweruptimer) > 3 and self.powercalculated: #Timers for powerup
                self.gamescreen.powerupobtained = False
                self.player.sprite.ok = False
                if self.option:
                    self.player2.sprite.ok = False
                self.powercalculated = False
                self.poweruptimer = 0


            self.aliencheckpos(self.gamescreen.gamewindow.left,self.gamescreen.gamewindow.right)
            if self.elapsedtime > self.requiredtime and not (self.dead or self.dead2): #Animation timers 
                self.alienAnimate()
                self.aliens.update(self.alien_direction)
                self.timecalculated = False
                self.elapsedtime = 0
            if self.dead or self.dead2:
                self.playerDeathAnimation() #player dead
                for laser in self.alien_lasers.sprites():
                    laser.kill()
                for laser in self.player.sprite.lasers.sprites():
                    laser.kill()
                if self.option:
                    for laser in self.player2.sprite.lasers.sprites():
                        laser.kill()
            
            self.spawnExtra()

            if not self.timecalculated:
                self.ani_time = time.time()
                self.timecalculated = True

            displayscreen.fill("black")

            if self.extra and (not self.dead and not self.dead2): #Extra timer
                self.extra.draw(displayscreen)
                val = self.extra.update()
                if not val:
                    self.extratimer = 0
                    self.extracalculated = False

            if not self.dead and not self.dead2:
                self.alien_lasers.update()
                self.alien_lasers.draw(displayscreen)

            self.player.draw(displayscreen)
            self.player.sprite.lasers.draw(displayscreen)
            if self.option:
                self.player2.draw(displayscreen)
                self.player2.sprite.lasers.draw(displayscreen)
            self.gamescreen.draw()
            #displayscreen.set_at((self.player.sprite.checker),"red") #For Testing Purposes
            self.aliens.draw(displayscreen)
            self.alien_lasers.draw(displayscreen)
            self.collisiondetection()
            self.removeAliens()
            
        else:
            return False
if __name__ == "__main__":
    pygame.init() # Pygame Initialisation and base variable's definitions.
    width=1280
    height=720
    base_width = 1280
    base_height = 720
    monitor_width, monitor_height = pygame.display.Info().current_w, pygame.display.Info().current_h
    background = pygame.image.load('./assets/background.jpg') #Loading the background images.
    background = pygame.transform.scale(background, (width, height))
    screen = pygame.display.set_mode((width,height),pygame.RESIZABLE) #Making the main screen.
    displayscreen = screen.copy() #Make a fakescreen to draw all objects onto so can resize this whole screen when a resize occurs.
    pygame.display.set_caption("PROJ")
    pygame.font.init()
    alaser = pygame.USEREVENT + 1
    ticks = 400
    mainmenu = Menu(width,height,screen) #Constructs objects for the main menu and the pause menu.
    pausemenu = PauseMenu(displayscreen,width,height)
    optionsmenu = OptionsMenu(displayscreen,width,height)
    pausestate = False
    running = False
    gameoverstate = False
    optionsstate = False
    firsttime = True
    coopmode = False
    clock = pygame.time.Clock()
    fullscreen = False
    warn = False
    while True:
        if not running and not pausestate and not gameoverstate and not optionsstate: #Creates a new game if in main menu.
            game = Game(base_width,base_height,displayscreen)
        keys = pygame.key.get_pressed() #Gets key's pressed each iteration.
        for event in pygame.event.get(): #Check events one by one
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.VIDEORESIZE: #Upon resize, sets width and height but doesn't let window be smaller than 800 x 600 for better usability.
                if event.type == pygame.VIDEORESIZE:
                    new_width = max(800, event.w)
                    new_height = max(600, event.h)
                    if not fullscreen:
                        screen = pygame.display.set_mode((new_width, new_height), pygame.RESIZABLE)
                    width, height = screen.get_size()
                    game.width, game.height = width, height
            elif event.type == pygame.KEYDOWN: #Key Checks
                if event.key == pygame.K_DOWN and not gameoverstate and not running and not optionsstate:
                    mainmenu.change(True)
                elif event.key == pygame.K_UP and not gameoverstate and not running and not optionsstate:
                    mainmenu.change(False)
                elif event.key == pygame.K_RETURN and not pausestate and not gameoverstate and not optionsstate and not running:
                    match mainmenu.index:
                        case 0:
                            running = True

                        case 1:
                            coopmode = True
                            running = True
                            game = Game(base_width,base_height,displayscreen,True)
                        case 2:
                            optionsstate = True

                elif event.key == pygame.K_TAB and (pausestate or gameoverstate or optionsstate): #Pause Menu key checks
                    running = False
                    pausestate = False
                    gameoverstate = False
                    optionsstate = False
                    firsttime = True
                    coopmode = False
                elif event.key == pygame.K_f:
                    if not fullscreen:
                        pygame.display.set_mode((monitor_width,monitor_height),pygame.FULLSCREEN | pygame.HWSURFACE)
                        width, height = screen.get_size()
                    else:
                        pygame.display.set_mode((1280,720),pygame.RESIZABLE)
                        width, height = screen.get_size()
                    fullscreen = not fullscreen
                elif event.key == pygame.K_p and pausestate:
                    running = True
                    pausestate = False
                elif event.key == pygame.K_ESCAPE:
                    running = False
                elif running and event.key == pygame.K_p: #Draw pause menu.
                    pausestate = True
                    running = False
                    if pausestate:
                        pausemenu.draw()
                elif gameoverstate:
                    if event.key == pygame.K_BACKSPACE:
                        game.gameover.username = game.gameover.username[0:-1]
                    elif event.key == pygame.K_RETURN:
                        if len(game.gameover.username):
                            if not game.gameover.savefunction(game.gamescreen.score):
                                game.gameover.warn = True
                            else:
                                gameoverstate = False
                    elif len(game.gameover.username) <= 4:
                        game.gameover.username += event.unicode
                elif optionsstate:
                    if event.key == pygame.K_DOWN:
                        if optionsmenu.twostate:
                            optionsmenu.twostate = False
                            optionsmenu.onestate = True
                    elif event.key == pygame.K_UP:
                        if optionsmenu.onestate:
                            optionsmenu.twostate = True
                            optionsmenu.onestate = False
                    elif event.key == pygame.K_RETURN and optionsmenu.onestate: #Options menu key checks
                        game.gameover.deletehighscores()
                        optionsmenu.onestate = not optionsmenu.onestate
                        optionsmenu.twostate = not optionsmenu.twostate
                    elif event.key == pygame.K_RETURN and optionsmenu.twostate:
                        if optionsmenu.aids:
                            optionsmenu.image = optionsmenu.solo_mode_image
                            optionsmenu.aids = False
                        else:
                            optionsmenu.image = optionsmenu.aids_base_image
                            optionsmenu.aids = True
            elif event.type == alaser and running:
                game.alien_shoot()  
        if gameoverstate:
            game.gameover.draw(game.gamescreen.score)
        elif optionsstate:
            list = game.gameover.topfive() #[score:username\n,score:username\n]
            optionsmenu.draw(list)
        elif running and not pausestate: #Run game each frame.
            game.run()
        screen.blit(pygame.transform.scale(displayscreen,(screen.get_width(),screen.get_height())),(0,0)) #Scales fakesceen correctly.
        if not running and not pausestate and not gameoverstate and not optionsstate:
            background = pygame.transform.scale(background, (width, height)) #Scales the background correctly.
            screen.blit(background, (0,0))
            mainmenu.draw() #Draws the menu.
        pygame.display.update() #Updates all display changes
        clock.tick(60) #Sets the FPS to 60s