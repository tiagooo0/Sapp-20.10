# --- PROA 6to - PreHackaton ---
# Ejemplo completo de imágenes y sonidos en Pygame
# Autor: Tiago Hürst (6° Programación)
# Materia: Programación IV

import pygame
import random
import sys

# --- INICIO DE PYGAME ---
pygame.init()
pygame.mixer.init()

# --- CONFIGURACIÓN DE PANTALLA ---
ANCHO, ALTO = 800, 600
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Mini Juego - PreHackaton ProA 6to (con sonidos)")

# --- CARGA DE IMÁGENES ---
try:
    fondo = pygame.image.load("img/fondo.jpg")
    fondo = pygame.transform.scale(fondo, (ANCHO, ALTO))

    jugador = pygame.image.load("img/jugador.png").convert_alpha()
    jugador = pygame.transform.scale(jugador, (80, 100))

    objeto = pygame.image.load("img/objeto.png").convert_alpha()
    objeto = pygame.transform.scale(objeto, (50, 50))

except Exception as e:
    print("Error al cargar las imágenes:", e)
    pygame.quit()
    sys.exit()

# --- CARGA DE SONIDOS ---
try:
    pygame.mixer.music.load("sounds/loop.mp3")  # loop de fondo (placeholder)
    pygame.mixer.music.set_volume(0.5)
    pygame.mixer.music.play(-1)  # -1 = loop infinito

    sonido_catch = pygame.mixer.Sound("sounds/catch.mp3")
    sonido_miss = pygame.mixer.Sound("sounds/fail.mp3")
except Exception as e:
    print("Error al cargar los sonidos:", e)

# --- VARIABLES ---
x, y = 100, 400               # Posición inicial del jugador
velocidad_jugador = 6
x_objeto = random.randint(0, ANCHO - 50)
y_objeto = 0
velocidad = 5                 # Velocidad de caída del objeto
clock = pygame.time.Clock()
ejecutando = True
score = 0

# Fuente para puntaje
font = pygame.font.SysFont(None, 36)

# --- BUCLE PRINCIPAL DEL JUEGO ---
while ejecutando:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            ejecutando = False

    # --- CONTROLES ---
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        x -= velocidad_jugador
        if x < 0:
            x = 0
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        x += velocidad_jugador
        if x > ANCHO - 80:
            x = ANCHO - 80

    # --- LÓGICA DEL JUEGO ---
    y_objeto += velocidad
    # Colisión simple (rectángulos)
    jugador_rect = pygame.Rect(x, y, 80, 100)
    objeto_rect = pygame.Rect(x_objeto, y_objeto, 50, 50)

    if jugador_rect.colliderect(objeto_rect):
        score += 1
        try:
            sonido_catch.play()
        except:
            pass
        # reiniciar objeto
        y_objeto = 0
        x_objeto = random.randint(0, ANCHO - 50)

    if y_objeto > ALTO:
        # se perdió (no lo agarró)
        try:
            sonido_miss.play()
        except:
            pass
        y_objeto = 0
        x_objeto = random.randint(0, ANCHO - 50)

    # --- DIBUJAR TODO ---
    pantalla.blit(fondo, (0, 0))
    pantalla.blit(objeto, (x_objeto, y_objeto))
    pantalla.blit(jugador, (x, y))

    # Mostrar puntaje
    score_surf = font.render(f"Puntaje: {score}", True, (255,255,255))
    pantalla.blit(score_surf, (10, 10))

    # --- ACTUALIZAR PANTALLA ---
    pygame.display.flip()
    clock.tick(60)

# --- SALIR DEL JUEGO ---
pygame.quit()
sys.exit()
