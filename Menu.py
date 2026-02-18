import pygame
from Constantes import *
from Funciones import *

pygame.init()
fondo_menu = pygame.transform.scale(pygame.image.load("texturas/fondo.jpg"),PANTALLA)
lista_texto_botones = ["Jugar","Ajustes","Dificultad","Rankings","Salir"]
lista_botones = crear_lista_botones("texturas/textura_respuesta.png",CENTRO_X,CENTRO_Y*0.75,len(lista_texto_botones),)
titulo = pygame.image.load("texturas/icono.png")

def mostrar_menu(pantalla: pygame.Surface, cola_eventos: list[pygame.event.Event]) -> str:
    """Funcion encargada de mostrar el menu de la partida.

    Args:
        pantalla (pygame.Surface): Superficie donde suceden los eventos del Menu.
        cola_eventos (list[pygame.event.Event]): Lista de eventos en el bucle de la partida.

    Returns:
        str: Devuelve la ventana menu o la ventana en la que se haya entrado al interactuar con el mismo.
    """    
    ventana = "menu"

    for evento in cola_eventos:
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            for i, boton in enumerate(lista_botones):
                if boton["rectangulo"].collidepoint(evento.pos):
                    SONIDO_CLICK.play()
                    ventana = lista_texto_botones[i].lower()

    pantalla.blit(fondo_menu, (0, 0))

    titulo_rect = titulo.get_rect()
    titulo_rect.center = (CENTRO_X,CENTRO_Y*0.25)
    pantalla.blit(titulo,titulo_rect)
    for i, boton in enumerate(lista_botones):

        pantalla.blit(boton["superficie"], boton["rectangulo"])

        texto_surf = FUENTE_TITULOS_35.render(lista_texto_botones[i], True, COLOR_NEGRO)
        texto_rect = texto_surf.get_rect(center=boton["rectangulo"].center)
        pantalla.blit(texto_surf, texto_rect)
    
    return ventana
