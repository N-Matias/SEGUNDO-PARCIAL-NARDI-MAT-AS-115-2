import pygame
from Constantes import *
from Funciones import *

pygame.init()

boton_volver = crear_elemento_juego(textura_volver,200,150,15,15,"topleft")

def mostrar_rankings(pantalla:pygame.Surface,cola_eventos:list[pygame.event.Event]) -> str:
    """Funcion encargada de mostrar el ranking de las partidas.

    Args:
        pantalla (pygame.Surface): Recibe la superficie donde debe mostrar el ranking.
        cola_eventos (list[pygame.event.Event]): Recibe la cola de eventos ocurridos en la ventana "Ranking".
        lista_rankings (list): Recibe la lista con el ranking a mostrar

    Returns:
        str: Devuelve la ventana actual o "Menu" en caso de tocar "Volver".
    """    
    ventana = "rankings"
    fondo_ranking = pygame.transform.scale(pygame.image.load("texturas/Fondo_ranking.jpeg"),PANTALLA)
    for evento in cola_eventos:
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            if boton_volver["rectangulo"].collidepoint(evento.pos):
                SONIDO_CLICK.play()
                ventana = "menu"
    
    pantalla.blit(fondo_ranking, (0, 0))
    
    lista_rankings = obtener_ranking()
    pantalla.blit(boton_volver["superficie"],boton_volver["rectangulo"])
    y = 240
    mostrar_texto(pantalla, "TOP 10:", (CENTRO_X*0.6, y), FUENTE_TOP_50, COLOR_NEGRO)
    for partida in lista_rankings:
        texto = f"{partida['nombre']} - {partida['puntaje']} pts - {partida['fecha']}"
        y += 40
        mostrar_texto(pantalla, texto, (CENTRO_X*0.6, y), FUENTE_TITULOS_35, COLOR_NEGRO)

    return ventana

def obtener_ranking():
    """Funcion encargada de obtener el ranking del archivo, ordenarlo por puntaje y filtrar los mejores 10 puntajes para mostrar en el juego.

    Returns:
        _type_: Devuelve una lista con las 10 mejores partidas ordenadas de mejor a peor.
    """    
    archivo = "partidas.json"

    if not os.path.exists(archivo):
        return []

    with open(archivo, "r", encoding="utf-8") as f:
        datos = json.load(f)

    partidas = datos["partidas"]

    partidas_ordenadas = sorted(partidas, key=lambda x: x["puntaje"], reverse=True)

    return partidas_ordenadas[:10]