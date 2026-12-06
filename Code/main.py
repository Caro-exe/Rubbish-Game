import pygame 
from random import randint
from os.path import join 

pygame.init()
WIND_WIDTH, WIND_HEIGHT = 500,500
display_surface = pygame.display.set_mode((WIND_WIDTH, WIND_HEIGHT))
pygame.display.set_caption("Pew pew")
running = True

# surface chud
# origin point is top left?!?!? T-T (x+ right y+ down)
surf = pygame.Surface((100,100))
surf.fill('orange')
x = 50
y = 50
#image surfaces
player_surf = pygame.image.load(join('image', 'ship.png')).convert_alpha()
player_surf = pygame.transform.smoothscale(player_surf, (100,100))

star_surf = pygame.image.load(join('image', 'star.png')).convert_alpha()
star_surf = pygame.transform.smoothscale(star_surf, (150,150))
star_positions = [(randint(0, WIND_WIDTH),randint (0, WIND_HEIGHT) ) for i in range(20)] 
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    # draw the game 
    display_surface.fill('darkblue')

    # draw a block
    x += 1 
    y += 1 
    for pos in star_positions:
            display_surface.blit(star_surf, pos)
    display_surface.blit(player_surf,(x, y))
    pygame.display.update()
pygame.quit()







