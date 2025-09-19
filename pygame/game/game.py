import pygame
from classes import Player, Ball
import time

def main():
    REFRESH_RATE = 60
    window_width = 700
    window_height = 500
    pygame.init()
    screen = pygame.display.set_mode((700, 500))
    screen.fill((255, 255, 255))
    player = Player()
    player.draw(screen)
    pygame.display.flip()
    finish = False
    elapsed_time = 0
    sound_file = "C:\\Users\\USER\\Downloads\\credits song for my death but im the final boss..mp3"
    pygame.mixer.init()
    pygame.mixer.music.load(sound_file)
    pygame.mixer.music.play()
    balls_list = pygame.sprite.Group()
    onesec = True
    clock = pygame.time.Clock()
    keys = {
        pygame.K_w: False,
        pygame.K_s: False,
        pygame.K_a: False,
        pygame.K_d: False
    }
    tim = 0.25
    tom=20
    speed = 5
    diagonal_speed_reduction = 0.7
    while not finish:
        if player.get_size() > 250:
            finish = True
        start_time = time.time()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                finish = True
            elif event.type == pygame.KEYDOWN:
                if event.key in keys:
                    keys[event.key] = True
            elif event.type == pygame.KEYUP:
                if event.key in keys:
                    keys[event.key] = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 4:  # Mouse wheel up
                    REFRESH_RATE += 3
                    tim -= 0.015
                elif event.button == 5:  # Mouse wheel down
                    if (REFRESH_RATE - 3 > 0):
                        REFRESH_RATE -= 3
                        tim += 0.015
        vx, vy = 0, 0
        if keys[pygame.K_w]:
            vy -= 5
        if keys[pygame.K_s]:
            vy += 5
        if keys[pygame.K_d]:
            vx += 5
        if keys[pygame.K_a]:
            vx -= 5
        if (keys[pygame.K_w] or keys[pygame.K_s]) and (keys[pygame.K_a] or keys[pygame.K_d]):
            vx *= diagonal_speed_reduction
            vy *= diagonal_speed_reduction
        player.set_v(vx, vy)

        if onesec:
            ball = Ball(player)
            balls_list.add(ball)
            onesec = False
        screen.fill((255, 255, 255))
        balls_to_remove = pygame.sprite.Group()
        for ball in balls_list:
            ball.update_loc()
            if ((((ball.get_x() - player.get_x()) ** 2) + (
                    ball.get_y() - player.get_y()) ** 2) ** 0.5 <= player.get_size() + ball.get_size()):
                balls_to_remove.add(ball)
                if ball.get_size() > player.get_size():
                    finish = True
                    print("you lose")
                else:
                    player.consume(ball)

            else:
                ball.draw(screen)
            if ball.get_time() > tom:
                balls_to_remove.add(ball)
                print(ball.get_time())

        balls_list.remove(balls_to_remove)
        player.update_loc()
        player.draw(screen)
        pygame.display.flip()
        clock.tick(REFRESH_RATE)
        # print(len(balls_list))
        a = time.time()
        elapsed_time += a - start_time
        for ball in balls_list:
            ball.set_time(ball.get_time() + a-start_time)
        # print(elapsed_time)
        if elapsed_time >= tim:
            elapsed_time = 0
            onesec = True


if __name__ == "__main__":
    main()
