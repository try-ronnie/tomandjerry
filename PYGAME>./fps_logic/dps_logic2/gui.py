import os
import pygame , sys
from pygame.locals import *

# Fix for GLX/OpenGL context errors - disable hardware acceleration
os.environ['SDL_VIDEODRIVER'] = 'x11'
os.environ['SDL_RENDER_DRIVER'] = 'software'
os.environ['LIBGL_ALWAYS_SOFTWARE'] = '1'

pygame.init()

# Use software rendering mode (no OpenGL)
SCREEN = pygame.display.set_mode((800,800))
pygame.display.set_caption('tom and jerry')

# setting fps counting and images 
clock = pygame.time.Clock() 

#colours 
BLACK = (0 ,0 ,0)
WHITE = (255 , 255 , 255)
RED = (255 , 0 ,0)
GREEN = (0, 255 ,0)
BLUE = (0,0,255)

#image loading 
cat_raw = pygame.image.load('tom.png').convert_alpha()
cat = pygame.transform.scale (cat_raw ,(200,200))
cat_left = pygame.transform.flip(cat , True ,False)
cat_x = 0
cat_y = 0 

#image would 
mouse_raw = pygame.image.load('jerry.jpg').convert_alpha()
mouse = pygame.transform.scale(mouse_raw, (150 ,150))
mouse_left = pygame.transform.flip(mouse, True ,False)
mouse_x = 600 # these are variables that help with saving the blitting values
mouse_y = 0 
direction = 'right'

running = True
while running:
    SCREEN.fill(WHITE)
    if direction == 'right':
        SCREEN.blit(cat , (cat_x ,cat_y))
        SCREEN.blit(mouse,(mouse_x,mouse_y))
        cat_x += 5
        if cat_x == 550:
            mouse_y = 600
            direction = 'down'
    if direction == 'down':
        SCREEN.blit(cat , (cat_x ,cat_y))
        SCREEN.blit(mouse,(mouse_x,mouse_y))
        cat_y += 5 
        if cat_y == 550:
            mouse_x = 100
            direction = 'left'
    if direction == 'left':
        SCREEN.blit(cat_left , (cat_x , cat_y))
        SCREEN.blit(mouse_left ,(mouse_x , mouse_y))
        cat_x -= 5
        if cat_x == 150:
            mouse_y = 100
            direction = 'up'
    if direction == "up":
        SCREEN.blit(cat_left , (cat_x , cat_y))
        SCREEN.blit(mouse_left ,(mouse_x , mouse_y))
        cat_y -= 5
        if cat_y == 150:
            direction = 'right'
            mouse_x = 600

    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
        
    # SCREEN.blit(cat,(cat_x,cat_y))#this is to add the cat image object to the surface object
    # SCREEN.blit(mouse,(mouse_x,mouse_y))# same thing to do with the mouse 
    pygame.display.update() # method that  updates the srface window object 
    clock.tick(30)
    