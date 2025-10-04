import pygame, random

class Mosquito:
    def __init__(self, ancho_pantalla, alto_pantalla):
        # 🦟 Cargar imagen
        self.img = pygame.image.load("imagenes/mosquito.png").convert_alpha()
        self.img = pygame.transform.scale(self.img, (120, 120))  # tamaño visible
        
        # 📍 Zona visible del fondo
        self.limite_izq = 256
        self.limite_der = 1024
        
        # 🎯 Nacimiento dentro del rango del fondo (no en el aire lateral)
        pos_x = random.randint(self.limite_izq + 50, self.limite_der - 50)
        pos_y = random.randint(-150, -50)
        self.rect = self.img.get_rect(center=(pos_x, pos_y))

        # 🔄 Movimiento random
        self.velocidad_y = random.randint(2, 5)
        self.velocidad_x = random.choice([-1, 1]) * random.uniform(0.8, 1.5)

    def mover(self):
        self.rect.y += self.velocidad_y
        self.rect.x += self.velocidad_x

        # 🔁 Rebote lateral solo dentro del fondo visible
        if self.rect.left <= self.limite_izq or self.rect.right >= self.limite_der:
            self.velocidad_x *= -1

        # 💨 Si llega al final del fondo, desaparece
        if self.rect.top > 720:
            return False
        return True

    def draw(self, screen):
        screen.blit(self.img, self.rect)
