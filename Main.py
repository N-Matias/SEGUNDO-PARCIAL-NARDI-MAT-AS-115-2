import pygame
from Funciones import *
from Constantes import *
from Preguntas import lista_preguntas

#Ventanas/Seccion del juego que vayamos a usar
from Menu import *
from Juego import *
from Ajustes import *
from Dificultad import *
from Terminado import *
from Rankings import *

pygame.init()
pygame.mixer.init()
pygame.display.set_caption("PREGUNTADOS")
pantalla = pygame.display.set_mode(PANTALLA)

pygame.display.set_icon(pygame.image.load("texturas/icono.png"))
reloj = pygame.time.Clock()
datos_juego = crear_datos_juego()
ventana_actual = "menu"
bandera_juego = False
musica_actual = None

while(True):

    reloj.tick(FPS)
    cola_eventos = pygame.event.get()
        
    for evento in cola_eventos:
        if evento.type == pygame.QUIT:
            ventana_actual = "salir"
    if ventana_actual == "menu":
        if musica_actual != musica_menu:
            detener_musica()
            musica_actual = musica_menu
            cambiar_musica_fondo(musica_actual,datos_juego)
        ventana_actual = mostrar_menu(pantalla,cola_eventos)
    elif ventana_actual == "jugar":
        if musica_actual != musica_partida:
            detener_musica()
            musica_actual  = musica_partida
            cambiar_musica_fondo(musica_actual,datos_juego)
        # if bandera_juego != True:
            random.shuffle(lista_preguntas)
            reiniciar_estadisticas(datos_juego)
            reiniciar_powerups(estado_powerups,contador)
            bandera_juego = False   
        ventana_actual = mostrar_juego(pantalla,cola_eventos,datos_juego)
    elif ventana_actual == "ajustes":
        if musica_actual != musica_ajustes:
            detener_musica()
            musica_actual  = musica_ajustes
            cambiar_musica_fondo(musica_actual,datos_juego)
        ventana_actual = mostrar_ajustes(pantalla,cola_eventos,datos_juego)
    elif ventana_actual == "dificultad":
        bandera_juego = False
        # reiniciar_estadisticas_auxiliar(datos_juego)
        ventana_actual = mostrar_dificultad(pantalla,cola_eventos,datos_juego)
    elif ventana_actual == "rankings":
        ventana_actual = mostrar_rankings(pantalla,cola_eventos)
    elif ventana_actual == "terminado":
        if bandera_juego == False:
            pygame.mixer.music.stop()
            bandera_juego = True
        ventana_actual = mostrar_game_over(pantalla,cola_eventos,datos_juego)
    elif ventana_actual == "salir":
        break
    
    pygame.display.flip()
    
pygame.quit()
