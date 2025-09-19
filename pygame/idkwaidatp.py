import pygame
from shapes import Pot
import random

def main():
    bg = (235, 46, 255)
    WINDOW_WIDTH = 700
    WINDOW_HEIGHT = 500
    pygame.init()
    size = (WINDOW_WIDTH, WINDOW_HEIGHT)
    screen = pygame.display.set_mode(size)
    img = pygame.image.load("C:\\Users\\USER\\Pictures\\Screenshots\\3_p.jpg")
    screen.blit(img, (0, 0))
    player_image = pygame.image.load("C:\\Users\\USER\\Pictures\\Screenshots\\alch.png").convert()
    player_image.set_colorkey(bg)
    REFRESH_RATE = 60
    pygame.display.flip()
    left = 1
    scroll = 2
    right = 3
    clock = pygame.time.Clock()
    finish = False
    pots_list = pygame.sprite.Group()
    new_pots_list = pygame.sprite.Group()
    while not finish:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                finish = True
            elif (event.type == pygame.MOUSEBUTTONDOWN and event.button == left):
                x, y = pygame.mouse.get_pos()
                pot = Pot(x, y)
                a=0
                z=0
                while(a ==0 or z==0):
                    a,z  = random.randint(-5, 5), random.randint(-3, 3)
                pot.set_v(a, z)
                pots_list.add(pot)
                # pygame.display.flip()
                # clock.tick(REFRESH_RATE)
            elif (event.type == pygame.KEYDOWN and event.key == pygame.K_w):
                print("idk")
        new_pots_list.empty()
        for pot in pots_list:
            pot.update_loc()
            x,y = pot.get_pos()
            vx,vy = pot.get_v()
            if x>WINDOW_WIDTH or x<0:
                pot.set_v(-vx,vy)
            if y>WINDOW_HEIGHT or y<0:
                pot.set_v(vx,-vy)
            pot.update_loc()
            pot_hit_list = pygame.sprite.spritecollide(pot, pots_list, False)
            if len(pot_hit_list)==1:
                new_pots_list.add(pot)
        pots_list.empty()
        for pot in new_pots_list:
            pots_list.add(pot)
        screen.blit(img, (0, 0))
        pots_list.draw(screen)
        pygame.display.flip()
        clock.tick(REFRESH_RATE)


if __name__ == "__main__":
    main()
