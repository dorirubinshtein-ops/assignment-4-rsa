import pygame


def main():
    WINDOW_WIDTH = 700
    WINDOW_HEIGHT = 500
    pygame.init()
    size = (WINDOW_WIDTH, WINDOW_HEIGHT)
    screen = pygame.display.set_mode(size)
    img = pygame.image.load("C:\\Users\\USER\\Pictures\\Screenshots\\3_p.jpg")
    screen.blit(img, (0, 0))
    clock = pygame.time.Clock()
    REFRESH_RATE = 60
    ball_x_pos = 101
    ball_y_pos = 101
    finish = False
    xadder=1
    yadder=1
    while not finish:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                finish = True
        screen.blit(img, (0, 0))
        # if(ball_x_pos-99>0 and ball_x_pos+101<701):
        if(ball_x_pos-100<0):
            xadder=1
        elif(ball_x_pos+101>701):
            xadder = -1
        # if (ball_y_pos -99 > 0 and ball_y_pos + 101 < 501):
        #     yadder = 1
        if (ball_y_pos -100 < 0):
            yadder = 1
        elif(ball_y_pos+101>501):
            yadder = -1
        ball_y_pos +=yadder
        ball_x_pos +=xadder
        pygame.draw.circle(screen, (0,255,255),[ball_x_pos, ball_y_pos], 100)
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