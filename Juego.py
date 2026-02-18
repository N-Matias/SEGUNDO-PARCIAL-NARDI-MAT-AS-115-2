import pygame
import time
from Constantes import *
from Preguntas import *
from Funciones import *


pygame.init()

global lista_respuestas_global, pregunta_anterior

tiempo_inicio = None
pasar_on  = "texturas/pasar_verde.png"
pasar_off = "texturas/pasar_rojo.png"

bomba_on  = "texturas/bomba_VERDE.png"
bomba_off = "texturas/bomba_roja.png"

x2_on     = "texturas/x2V.png"
x2_off    = "texturas/x2R.png"

chance_on  = "texturas/segunda_chance_verde.png"
chance_off = "texturas/segunda_chance_roja.png"

fondo_juego = pygame.transform.scale(pygame.image.load("texturas/fondo.jpg"), PANTALLA)


botones = {
    "bomba": {
        "on":  crear_elemento_juego(bomba_on,ALTO_POWER_UP,ANCHO_POWER_UP,CENTRO_X*1.9,CENTRO_Y*1.5,"topleft"),
        "off": crear_elemento_juego(bomba_off,ALTO_POWER_UP,ANCHO_POWER_UP,CENTRO_X*1.9,CENTRO_Y*1.5,"topleft")
    },

    "x2": {
        "on":  crear_elemento_juego(x2_on,ALTO_POWER_UP,ANCHO_POWER_UP,CENTRO_X*1.9,CENTRO_Y*1.25,"topleft"),
        "off": crear_elemento_juego(x2_off,ALTO_POWER_UP,ANCHO_POWER_UP,CENTRO_X*1.9,CENTRO_Y*1.25,"topleft")
    },

    "doble_chance": {
        "on":  crear_elemento_juego(chance_on,ALTO_POWER_UP,ANCHO_POWER_UP,CENTRO_X*1.9,CENTRO_Y,"topleft"),
        "off": crear_elemento_juego(chance_off,ALTO_POWER_UP,ANCHO_POWER_UP,CENTRO_X*1.9,CENTRO_Y,"topleft")
    },

    "pasar": {
        "on":  crear_elemento_juego(pasar_on,ALTO_POWER_UP,ANCHO_POWER_UP,CENTRO_X*1.9,CENTRO_Y*0.75,"topleft"),
        "off": crear_elemento_juego(pasar_off,ALTO_POWER_UP,ANCHO_POWER_UP,CENTRO_X*1.9,CENTRO_Y*0.75,"topleft")
    }
}

estado_powerups = {
    "bomba": False,
    "x2": False,
    "doble_chance": False,
    "pasar": False
}

contador = {
    "0": False,  # bomba
    "1": False,  # x2
    "2": False,  # doble_chance
    "3": False   # pasar
}


def mostrar_juego(pantalla:pygame.Surface, cola_eventos:list[pygame.event.Event], datos_juego:dict) -> str:
    """Funcion encargada de mostrar y administrar los eventos que ocurren en la ventana "Jugar".

    Args:
        pantalla (pygame.Surface): Superficie donde se desarrollan los eventos del juego.
        cola_eventos (list[pygame.event.Event]): Lista de eventos en el bucle de juego actual.
        datos_juego (dict): Datos de la partida

    Returns:
        str: Retorna la ventana de "Jugar" en caso de que la partida este en curso, o la ventana "Terminado" cuando la partida finaliza.
    """    
    ventana = "jugar"
    global tiempo_inicio, lista_respuestas_global, pregunta_anterior
    
    if tiempo_inicio is None:
        tiempo_inicio = time.time()
        # datos_juego["tiempo_limite"] = datos_juego["tiempo_restante"]

    cuadro_pregunta = crear_elemento_juego("texturas/fondo_preguntas.png", ANCHO_PREGUNTA, ALTO_PREGUNTA, CENTRO_X, CENTRO_Y*0.5)

    pregunta_actual = obtener_pregunta_actual(datos_juego, lista_preguntas)
    # print("Este es el tamaño de la pregunta actual: ")
    # print(FUENTE_ARIAL_30.size(pregunta_actual["descripcion"]))
    
    if 'lista_respuestas_global' not in globals() or pregunta_actual != pregunta_anterior:
        lista_respuestas_global = crear_lista_respuestas("texturas/textura_respuesta.png", CENTRO_X, CENTRO_Y, 4)
        pregunta_anterior = pregunta_actual

    lista_respuestas = lista_respuestas_global

    for evento in cola_eventos:
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            power_ups(evento.pos)

            if estado_powerups["pasar"]:
                estado_powerups["pasar"] = False
                contador["3"] = True
                pasar_pregunta(datos_juego, lista_preguntas)

            responder_pregunta_pygame(lista_respuestas, evento.pos, SONIDO_CLICK,
                                      datos_juego, lista_preguntas, pregunta_actual)

            pregunta_actual = obtener_pregunta_actual(datos_juego, lista_preguntas)
            cuadro_pregunta = crear_elemento_juego("texturas/fondo_preguntas.png", ANCHO_PREGUNTA, ALTO_PREGUNTA, CENTRO_X, CENTRO_Y*0.5)

    tiempo_transcurrido = time.time() - tiempo_inicio
    tiempo_restante = datos_juego["tiempo_restante"]
    tiempo_limite = datos_juego["tiempo_limite"]
    datos_juego["tiempo_restante"] = max(0, tiempo_limite - int(tiempo_transcurrido))

    if tiempo_restante == 0 or datos_juego.get("cantidad_vidas") == 0:
        tiempo_inicio = None
        ventana = "terminado"

    pantalla.blit(fondo_juego, (0, 0))
    mostrar_datos_juego_pygame(pantalla, datos_juego)
    mostrar_pregunta_pygame(pregunta_actual, pantalla, cuadro_pregunta, lista_respuestas)

    dibujar_elementos(pantalla, botones["bomba"]["off"] if contador["0"] else botones["bomba"]["on"])
    dibujar_elementos(pantalla, botones["x2"]["off"] if contador["1"] else botones["x2"]["on"])
    dibujar_elementos(pantalla, botones["doble_chance"]["off"] if contador["2"] else botones["doble_chance"]["on"])
    dibujar_elementos(pantalla, botones["pasar"]["off"] if contador["3"] else botones["pasar"]["on"])
    return ventana
   


def power_ups(pos_mouse: tuple):
    """Funcion encargada de mostrar los botones de power ups del juego y permitir al usuario interactuar con ellos a traves de clicks del mouse.

    Args:
        pos_mouse (tuple): Recibe la posicion en la que el usuario realiza clicks.
    """    
    if botones["x2"]["on"]["rectangulo"].collidepoint(pos_mouse):
        if contador["1"] == False:
            SONIDO_SELECCIONAR.play()
            estado_powerups["x2"] = True
            contador["1"] = True
        else:
            SONIDO_ERROR.play()

    elif botones["pasar"]["on"]["rectangulo"].collidepoint(pos_mouse):
        if contador["3"] == False:
            SONIDO_SELECCIONAR.play()
            estado_powerups["pasar"] = True
            contador["3"] = True
        else:
            SONIDO_ERROR.play()

    elif botones["bomba"]["on"]["rectangulo"].collidepoint(pos_mouse):
        if contador["0"] == False:
            SONIDO_SELECCIONAR.play()
            estado_powerups["bomba"] = True
            contador["0"] = True
        else:
            SONIDO_ERROR.play()

    elif botones["doble_chance"]["on"]["rectangulo"].collidepoint(pos_mouse):
        if contador["2"] == False:
            SONIDO_SELECCIONAR.play()
            estado_powerups["doble_chance"] = True
            contador["2"] = True
        else:
            SONIDO_ERROR.play()


def dibujar_elementos(pantalla: pygame.Surface, *botones):
    """Funcion encargada de dibujar los botones en pantalla

    Args:
        pantalla (pygame.Surface): Superficie donde se dibujan los botones.
        botones (dict): Diccionario que contiene diccionarios con los datos de los botones a plasmar en pantalla.
    """    
    for boton in botones:
        if boton:
            pantalla.blit(boton["superficie"], boton["rectangulo"])
