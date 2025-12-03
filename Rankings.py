import pygame
from Constantes import *
from Funciones import *

pygame.init()

boton_volver = crear_elemento_juego("texturas/textura_respuesta.png",100,40,10,10,"topleft")

def mostrar_rankings(pantalla:pygame.Surface,cola_eventos:list[pygame.event.Event],lista_rankings:list) -> str:
    ventana = "rankings"
    fondo_ranking = pygame.transform.scale(pygame.image.load("texturas/fondo_ranking.jpg"),PANTALLA)
    for evento in cola_eventos:
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            if boton_volver["rectangulo"].collidepoint(evento.pos):
                SONIDO_CLICK.play()
                ventana = "menu"
    
    pantalla.blit(fondo_ranking, (0, 0))
    
    lista_rankings = obtener_ranking()
    pantalla.blit(boton_volver["superficie"],boton_volver["rectangulo"])
    y = 240
    mostrar_texto(pantalla, "TOP 10:", (CENTRO_X*0.75, y), FUENTE_TITULOS_35, COLOR_ROJO)
    for partida in lista_rankings:
        texto = f"{partida['nombre']} - {partida['puntaje']} pts - {partida['fecha']}"
        y += 40
        mostrar_texto(pantalla, texto, (CENTRO_X*0.75, y), FUENTE_TITULOS_35, COLOR_ROJO)
    mostrar_texto(boton_volver["superficie"],"VOLVER",(5,5),FUENTE_ARIAL_20,COLOR_BLANCO)

    return ventana
    