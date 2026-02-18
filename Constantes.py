import pygame

pygame.init()
info = pygame.display.Info()

#COLORES
COLOR_BLANCO = (255,255,255)
COLOR_NEGRO = (0,0,0)
COLOR_VERDE = (0,255,0)
COLOR_ROJO = (255,0,0)
COLOR_AZUL = (18,58,240)
COLOR_VIOLETA = (134,23,219)
COLOR_DORADO = (212,175,55)
BLANCO_CREMA = (245, 245, 245)
GRIS_METALICO_OSCURO = (90, 90, 95)

#PANTALLA
ANCHO = 600
ALTO = 600
ANCHO_PANTALLA = info.current_w  
ALTO_PANTALLA  = info.current_h
PANTALLA = (ANCHO_PANTALLA,ALTO_PANTALLA)
FPS = 30
CENTRO_X = ANCHO_PANTALLA/2
CENTRO_Y = ALTO_PANTALLA/2

#ELEMENTOS JUEGO
ANCHO_PREGUNTA = 1000
ALTO_PREGUNTA = 90
ANCHO_RESPUESTA = 250
ALTO_RESPUESTA = 80
ANCHO_BOTON = 300
ALTO_BOTON = 70
ALTO_POWER_UP = 60
ANCHO_POWER_UP = 60


POS_X_BOTON = (ANCHO - ANCHO_BOTON) / 2

#LOGICA JUEGO
CANTIDAD_VIDAS = 3
PUNTUACION_ACIERTO = 100
PUNTUACION_ERROR = 25
TIEMPO_TOTAL = 30

#FUENTES
FUENTE_ARIAL_20 = pygame.font.SysFont("Arial",20,False)
FUENTE_ARIAL_25 = pygame.font.SysFont("Arial",25,False)
FUENTE_ARIAL_30 = pygame.font.SysFont("Arial",30,False)
FUENTE_ARIAL_30_NEGRITA = pygame.font.SysFont("Arial",30,True)
FUENTE_ARIAL_50 = pygame.font.SysFont("Arial",50,False)
FUENTE_TITULOS_35 = pygame.font.Font("fuentes/Para las preguntas.ttf",35)
FUENTE_PREGUNTAS_25 = pygame.font.Font("fuentes/Para las preguntas.ttf",25)
FUENTE_BONUS_35 = pygame.font.Font("fuentes/Para las preguntas.ttf",35)
FUENTE_TOP_50 = pygame.font.Font("fuentes/Top10.ttf",50)
FUENTE_DIFICULTAD_25 = pygame.font.Font("fuentes/BebasNeue-Regular.ttf",35)

#SONIDOS

SONIDO_CLICK = pygame.mixer.Sound("sonidos/click.mp3")
SONIDO_ERROR = pygame.mixer.Sound("sonidos/error.mp3")
SONIDO_SELECCIONAR = pygame.mixer.Sound("sonidos/seleccionar_opcion.mp3")

#MUSICA
musica_menu = "sonidos/musica_menu.mp3"
musica_partida = "sonidos/musica_partida.mp3"
musica_ajustes = "sonidos/musica_ajustes.mp3"

#TEXTURAS
textura_mute_on = "texturas/mute_on.png"
textura_mute_off = "texturas/mute.png"
textura_volver = "texturas/boton_volver.png"
textura_mas = "texturas/mas.png"
textura_menos = "texturas/menos.png"

#FONDOS
fondo_ajustes = "texturas/fondo_ajustes.jpg"
fondo_dificultad = "texturas/fondo_dificultad.png"