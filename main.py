import pygame, sys
from pygame_config import*
from config import*
from player import Bala, Player
from mosquito import Mosquito
import random
import sys
import traceback

pygame.init()
pygame.display.set_caption("MAXI EL EXTERMINADOR")

screen = pantalla_config()
clock = clock_config()
running = True

# FONDOS DE NIVELES
fondo_nivel_1 = pygame.image.load("imagenes/fondo_nivel_1.png").convert()
fondo_nivel_1 = pygame.transform.scale(fondo_nivel_1, (768, 1152))
fondo_nivel_1_rect = fondo_nivel_1.get_rect(center=screen.get_rect().center)

fondo_nivel_2 = pygame.image.load("imagenes/fondo_nivel_2.png").convert()
fondo_nivel_2 = pygame.transform.scale(fondo_nivel_2, (768, 1152))
fondo_nivel_2_rect = fondo_nivel_2.get_rect(center=screen.get_rect().center)

# Nivel actual
nivel = 1
inicio_nivel = pygame.time.get_ticks()  # tiempo en milisegundos



pygame.image.load("imagenes/mosquito.png").convert_alpha()

jug_img = pygame.image.load("imagenes/jugador.png").convert_alpha()
jug_img = pygame.transform.rotozoom(jug_img,0,0.5)
jug_rect = jug_img.get_rect()

player = Player(screen.get_rect())
mosquitos = []
spawn_timer = 0

# Sistema de juego
puntaje = 0
vidas = 5
mosquitos_perdidos = 0

# Fuente para texto
font = pygame.font.SysFont(None, 48)

while running:
    # -----------------------------
    # EVENTOS DEL SISTEMA
    # -----------------------------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # -----------------------------
    # CAMBIO DE NIVEL AUTOMÁTICO
    # -----------------------------
    tiempo_actual = pygame.time.get_ticks()
    tiempo_transcurrido = (tiempo_actual - inicio_nivel) / 1000  # segundos

    if nivel == 1 and tiempo_transcurrido >= 20:
        nivel = 2
        inicio_nivel = pygame.time.get_ticks()  # reinicia el cronómetro
        print("🦟 Nivel 2: Más mosquitos y nuevo fondo!")

    # -----------------------------
    # ACTUALIZAR LÓGICA
    # -----------------------------
    player.handle_input()
    player.update()

    # 🦟 Generar mosquitos según el nivel
    spawn_timer += 1
    if nivel == 1:
        frecuencia = 60  # 1 mosquito por segundo
    else:
        frecuencia = 30  # 2 mosquitos por segundo (más rápido)

    if spawn_timer > frecuencia:
        mosquitos.append(Mosquito(1280, 720))
        spawn_timer = 0

    # -----------------------------
    # DIBUJAR EN PANTALLA
    # -----------------------------
    screen.fill((173, 216, 230))  # color de fondo

    # Fondo depende del nivel
    if nivel == 1:
        screen.blit(fondo_nivel_1, fondo_nivel_1_rect)
    else:
        screen.blit(fondo_nivel_2, fondo_nivel_2_rect)

        # Dibujar y mover mosquitos
    for m in mosquitos[:]:
        if not m.mover():
            mosquitos.remove(m)
            mosquitos_perdidos += 1

            # Si se pierden 5 mosquitos, se pierde una vida
            if mosquitos_perdidos >= 5:
                vidas -= 1
                mosquitos_perdidos = 0
                print(f"💔 Vida perdida! Te quedan {vidas}")

                if vidas <= 0:
                    print("💀 GAME OVER")
                    running = False

        else:
            # Si hay bala activa y choca con mosquito
            if player.bala_activa and m.rect.colliderect(player.bala_activa.rect):
                mosquitos.remove(m)
                player.bala_activa = None
                puntaje += 1
                print(f"🦟 Mosquito eliminado! Total: {puntaje}")
            else:
                m.draw(screen)# Dibujar y mover mosquitos
    for m in mosquitos[:]:
        if not m.mover():
            mosquitos.remove(m)
            mosquitos_perdidos += 1

            # Si se pierden 5 mosquitos, se pierde una vida
            if mosquitos_perdidos >= 5:
                vidas -= 1
                mosquitos_perdidos = 0
                print(f"💔 Vida perdida! Te quedan {vidas}")

                if vidas <= 0:
                    print("💀 GAME OVER")
                    running = False

        else:
            # Si hay bala activa y choca con mosquito
            if player.bala_activa and m.rect.colliderect(player.bala_activa.rect):
                mosquitos.remove(m)
                player.bala_activa = None
                puntaje += 1
                print(f"🦟 Mosquito eliminado! Total: {puntaje}")
            else:
                m.draw(screen)

    # Dibujar jugador
    player.draw(screen)

    # Mostrar puntaje y vidas
    texto_puntaje = font.render(f"🪓 Mosquitos: {puntaje}", True, (255, 255, 255))
    texto_vidas = font.render(f"❤️ Vidas: {vidas}", True, (255, 255, 255))
    screen.blit(texto_puntaje, (40, 20))
    screen.blit(texto_vidas, (1000, 20))


    # -----------------------------
    # ACTUALIZAR PANTALLA
    # -----------------------------
    pygame.display.flip()
    clock.tick(60)




pygame.quit()
sys.exit()

