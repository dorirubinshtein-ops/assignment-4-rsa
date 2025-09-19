import pygame
white =(255,255,255)
moving_image = "C:\\Users\\USER\\OneDrive\\תמונות\\צילומי מסך\\secpotion.png"
hor_velo =3
ver_velo =5
class Pot(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()
        self.image=pygame.image.load(moving_image).convert()
        self.image.set_colorkey(white)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.__vx = hor_velo
        self.__vy = ver_velo

    def set_v(self, vx, vy):
        self.__vx = vx
        self.__vy = vy
    def update_loc(self):
        self.rect.x+=self.__vx
        self.rect.y+=self.__vy
    def get_pos(self):
        return self.rect.x,self.rect.y
    def get_v(self):
        return self.__vx,self.__vy