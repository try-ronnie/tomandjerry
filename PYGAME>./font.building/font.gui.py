import pygame , sys
from pygame.locals import *

pygame.init()# initialzie pygame lib

SCREEN = pygame.display.set_mode((400,400))
pygame.display.set_caption('font display')

#prep

#colour 
BLACK = (0,0,0)
WHITE = (255 ,255, 255)
GREEN = (0,255,0)
BLUE = (0,0,255)
#
fontobj = pygame.font.Font('freesansbold.ttf' , 32) # THIS returns a font object ....
textobj = fontobj.render('hello wprd' ,True, GREEN , BLUE) # this renders the font object with the required text and colour
textrect0bj = textobj.get_rect()
textrect0bj.center = (200,150)

#loop
running = True
while running:
    SCREEN.fill(BLACK)
    SCREEN.blit(textobj , textrect0bj)
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
    pygame.display.update() #updates the screen
