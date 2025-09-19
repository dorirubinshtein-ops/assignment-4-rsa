import pygame
import random
import time

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.size = 10  # Diameter of the player's circle
        self.color = (0, 0, 255)  # Blue color for the player
        self.image = pygame.Surface((self.size * 2, self.size * 2), pygame.SRCALPHA)
        pygame.draw.circle(self.image, self.color, (self.size, self.size), self.size)
        self.rect = self.image.get_rect(center=(350, 250))
        self.vx = 0
        self.vy = 0

    def set_v(self, vx, vy):
        self.vx = vx
        self.vy = vy

    def update_loc(self):
        self.rect.x += self.vx
        self.rect.y += self.vy

    def draw(self, screen):
        screen.blit(self.image, self.rect)

    def get_size(self):
        return self.size

    def get_x(self):
        return self.rect.centerx

    def get_y(self):
        return self.rect.centery

    def consume(self, ball):
        self.size += ball.get_size() // 2
        self.image = pygame.Surface((self.size * 2, self.size * 2), pygame.SRCALPHA)
        pygame.draw.circle(self.image, self.color, (self.size, self.size), self.size)
        self.rect = self.image.get_rect(center=self.rect.center)
class Ball(pygame.sprite.Sprite):
    def __init__(self, player):
        super().__init__()
        self.size = random.randint(1, 50)  # Size between 1 and 100
        self.color = (255, 0, 0)  # Red color for the ball
        self.image = pygame.Surface((self.size * 2, self.size * 2), pygame.SRCALPHA)
        pygame.draw.circle(self.image, self.color, (self.size, self.size), self.size)

        # Randomly choose an edge to place the ball
        edge = random.choice(['top', 'bottom', 'left', 'right'])

        if edge == 'top':
            self.rect = self.image.get_rect(
                center=(
                    random.randint(self.size, 700 - self.size),
                    self.size
                )
            )
        elif edge == 'bottom':
            self.rect = self.image.get_rect(
                center=(
                    random.randint(self.size, 700 - self.size),
                    500 - self.size
                )
            )
        elif edge == 'left':
            self.rect = self.image.get_rect(
                center=(
                    self.size,
                    random.randint(self.size, 500 - self.size)
                )
            )
        elif edge == 'right':
            self.rect = self.image.get_rect(
                center=(
                    700 - self.size,
                    random.randint(self.size, 500 - self.size)
                )
            )

        # Calculate velocity inversely proportional to size
        base_speed = 0.5  # Base speed for the smallest balls
        speed_reduction_factor = 100  # Factor to control speed reduction
        self.vx = random.choice([-1, 1]) * (base_speed / (self.size / speed_reduction_factor))
        self.vy = random.choice([-1, 1]) * (base_speed / (self.size / speed_reduction_factor))

        self.creation_time = time.time()
        self.player = player

    def update_loc(self):
        self.rect.x += self.vx
        self.rect.y += self.vy

        # Bounce off walls
        if self.rect.left < 0 or self.rect.right > 700:
            self.vx = -self.vx
        if self.rect.top < 0 or self.rect.bottom > 500:
            self.vy = -self.vy

    def draw(self, screen):
        screen.blit(self.image, self.rect)

    def get_size(self):
        return self.size

    def get_x(self):
        return self.rect.centerx

    def get_y(self):
        return self.rect.centery

    def get_time(self):
        return time.time() - self.creation_time

    def set_time(self, new_time):
        self.creation_time = time.time() - new_time
