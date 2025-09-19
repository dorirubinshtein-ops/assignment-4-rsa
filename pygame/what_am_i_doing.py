import pygame


def main():
    WINDOW_WIDTH = 700
    WINDOW_HEIGHT = 500
    pygame.init()
    size = (WINDOW_WIDTH, WINDOW_HEIGHT)
    screen = pygame.display.set_mode(size)
    img = pygame.image.load("C:\\Users\\USER\\Pictures\\Screenshots\\3_p.jpg")
    player_image = pygame.image.load("C:\\Users\\USER\\Pictures\\Screenshots\\alch.png").convert()
    sound_file = "C:\\Users\\USER\\Downloads\\Home - We're Finally Landing.mp3"
    pygame.mixer.init()
    pygame.mixer.music.load(sound_file)
    pygame.mixer.music.play()
    bg = (235, 46, 255)
    player_image.set_colorkey(bg)
    screen.blit(img, (0, 0))
    clock = pygame.time.Clock()
    REFRESH_RATE = 60
    x_pos = 0
    y_pos = 0
    finish = False
    xadder=1
    yadder=1
    pressed = 0
    pygame.mouse.set_visible(0)
    go=True
    while not finish:
        for event in pygame.event.get():
            if not go:
                pygame.mixer.music.pause()
            if go:
                pygame.mixer.music.unpause()
            if event.type == pygame.QUIT:
                finish = True
            if event.type==pygame.MOUSEBUTTONDOWN and event.button == 3:
                go =not(go)
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and go:
                if pressed == 0:
                    pressed += 1
                    player_image.set_colorkey(None)
                else:
                    pressed -= 1
                    player_image.set_colorkey(bg)
            if event.type == pygame.MOUSEWHEEL and event.y > 0:
                REFRESH_RATE += 3
            if event.type == pygame.MOUSEWHEEL and event.y <0:
                REFRESH_RATE -= 3
        if go:
            screen.blit(img, (0, 0))
            if(x_pos<0):
                xadder=1
            elif(x_pos+64>700):
                xadder = -1
            if (y_pos < 0):
                yadder = 1
            elif(y_pos+64>500):
                yadder = -1
            y_pos +=yadder
            x_pos +=xadder
            screen.blit(player_image,(x_pos,y_pos))
            pygame.display.flip()
            clock.tick(REFRESH_RATE)

    pygame.display.flip()
    pygame.display.set_caption("Game")
    finish = False
    while not finish:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                finish = True


if __name__=="__main__":
    main()