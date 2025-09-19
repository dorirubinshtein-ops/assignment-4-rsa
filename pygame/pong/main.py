import pygame
import random
import math
import time
screen_width = 800
screen_height = 600

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height, color, controls):
        super().__init__()
        self.image = pygame.Surface((width, height))
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.width = width
        self.height = height
        self.controls = controls
        self.speed = 8
    def update(self, keys):
        if keys[self.controls['up']]:
            self.rect.y -= self.speed
        if keys[self.controls['down']]:
            self.rect.y += self.speed

        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > screen_height:
            self.rect.bottom = screen_height

    def draw(self, screen):
        screen.blit(self.image, self.rect.topleft)





class Ball(pygame.sprite.Sprite):
    def __init__(self, x, y, radius, color):
        super().__init__()
        self.radius = radius
        self.image = pygame.Surface((2 * radius, 2 * radius), pygame.SRCALPHA)
        pygame.draw.circle(self.image, color, (radius, radius), radius)
        self.rect = self.image.get_rect(center=(x, y))
        self.dx = random.choice([-4, 4])
        self.dy = random.choice([-4, 4])
        self.speed = 4
        self.acceleration = 1.2  # Speed multiplier in case of collision

    def update(self):
        self.rect.x += self.dx
        self.rect.y += self.dy
        if self.rect.top <= 0 or self.rect.bottom >= pygame.display.get_surface().get_height():
            self.dy = -self.dy

    def reset(self):
        self.rect.center = (pygame.display.get_surface().get_width() // 2,
                            pygame.display.get_surface().get_height() // 2)
        self.dx = random.choice([-4, 4])
        self.dy = random.choice([-4, 4])
        self.speed = 4
        self.apply_speed()

    def apply_speed(self):
        # normalization
        norm = math.hypot(self.dx, self.dy)
        self.dx = (self.dx / norm) * self.speed
        self.dy = (self.dy / norm) * self.speed

    def accelerate(self):
        self.speed *= self.acceleration
        self.apply_speed()

    def draw(self, screen):
        screen.blit(self.image, self.rect.topleft)

def draw_score(screen, font, player1_score, player2_score):
    player1_score=str(player1_score)
    player2_score=str(player2_score)
    p1text= font.render(player1_score,True,(255,255,255))
    p2text=font.render(player2_score,True,(255,255,255))
    screen.blit(p2text,(screen_width//2-20,20))
    screen.blit(p1text,(screen_width//2+20,20))
def main():
    pygame.init()
    font = pygame.font.Font(None, 36)
    onescore=0
    twoscore=0
    screen = pygame.display.set_mode((screen_width, screen_height))
    white = (255, 255, 255)
    player1_controls = {'up': pygame.K_w, 'down': pygame.K_s}
    player2_controls = {'up': pygame.K_UP, 'down': pygame.K_DOWN}

    player1 = Player(50, screen_height // 2 - 30, 10, 60, white, player1_controls)
    player2 = Player(screen_width - 60, screen_height // 2 - 30, 10, 60, white, player2_controls)

    ball = Ball(screen_width // 2, screen_height // 2, 10, white)

    all_sprites = pygame.sprite.Group()
    all_sprites.add(player1, player2, ball)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()

        # Update the sprites
        player1.update(keys)
        player2.update(keys)
        ball.update()

        # Check for collision between ball and players
        if pygame.sprite.collide_rect(ball, player1) or pygame.sprite.collide_rect(ball, player2):
            ball.dx = -ball.dx
            ball.accelerate()
        if ball.rect.left <= 0:
            onescore += 1
            ball.reset()
            time.sleep(2)
        elif ball.rect.right >= screen_width:
            twoscore += 1
            ball.reset()
            time.sleep(2)

        # Fill the screen with black
        screen.fill((0, 0, 0))

        # Draw all sprites
        all_sprites.draw(screen)
        draw_score(screen, font, onescore, twoscore)
        # Update the display
        pygame.display.flip()
        # Cap the frame rate
        pygame.time.Clock().tick(60)

pygame.quit()
if __name__=="__main__":
    main()