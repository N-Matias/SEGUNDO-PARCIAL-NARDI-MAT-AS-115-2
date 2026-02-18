import pygame
from Constantes import *
from Funciones import *

pygame.init()

fondo_ajustes = pygame.transform.scale(pygame.image.load(fondo_dificultad),PANTALLA)
boton_facil = crear_elemento_juego("texturas/Facil2.png",755,125,CENTRO_X,CENTRO_Y*1.3,"center")
boton_normal = crear_elemento_juego("texturas/Normal2.png",755,125,CENTRO_X,CENTRO_Y*1.05,"center")
boton_dificil = crear_elemento_juego("texturas/Dificil2.png",755,125,CENTRO_X,CENTRO_Y*0.8,"center")
boton_personalizado = crear_elemento_juego("texturas/Personalizado2.png",755,125,CENTRO_X,CENTRO_Y*0.55,"center")
boton_volver = crear_elemento_juego(textura_volver,200,150,15,15,"topleft")
bandera=False
#Ayudas para ajustar la posicion y el tamaño de los botones:
pos_y = CENTRO_Y * 1.75

ancho_boton = 60

espacio_pares = 40  

inicio_x = CENTRO_X - (4 * (ancho_boton * 2 + espacio_pares) - espacio_pares) / 2

subir_vida = crear_elemento_juego(textura_mas, ancho_boton, 60, inicio_x, pos_y, "topleft")
bajar_vida = crear_elemento_juego(textura_menos, ancho_boton, 60, inicio_x + ancho_boton, pos_y, "topleft")

subir_tiempo = crear_elemento_juego(textura_mas, ancho_boton, 60, inicio_x + 2*(ancho_boton + espacio_pares), pos_y, "topleft")
bajar_tiempo = crear_elemento_juego(textura_menos, ancho_boton, 60, inicio_x + 2*(ancho_boton + espacio_pares) + ancho_boton, pos_y, "topleft")

puntos_ganados_subir = crear_elemento_juego(textura_mas, ancho_boton, 60, inicio_x + 4*(ancho_boton + espacio_pares), pos_y, "topleft")
puntos_ganados_bajar = crear_elemento_juego(textura_menos, ancho_boton, 60, inicio_x + 4*(ancho_boton + espacio_pares) + ancho_boton, pos_y, "topleft")

puntos_perdidos_subir = crear_elemento_juego(textura_mas, ancho_boton, 60, inicio_x + 6*(ancho_boton + espacio_pares), pos_y, "topleft")
puntos_perdidos_bajar = crear_elemento_juego(textura_menos, ancho_boton, 60, inicio_x + 6*(ancho_boton + espacio_pares) + ancho_boton, pos_y, "topleft")


def mostrar_datos_dificultad(pantalla:pygame.Surface,datos_juego:dict):
    """La funcion muestra los datos del jugador(En este caso tiempo limite, puntos por acierto, puntos por equivocacion y vidas) en la pantalla actual.

    Args:
        pantalla (pygame.Surface): Superficie actual donde mostrar los datos recibidos.
        datos_juego (dict): Diccionario que contiene los datos del jugador con los que mostrara los requeridos en pantalla.
    """    
    mostrar_texto(pantalla,f"Tiempo limite: {datos_juego.get("tiempo_limite")} s",(CENTRO_X,CENTRO_Y*0.1),FUENTE_DIFICULTAD_25,BLANCO_CREMA)
    mostrar_texto(pantalla,f"Puntos por acierto: {datos_juego.get("puntos_ganados")}",(CENTRO_X*0.5,CENTRO_Y*0.2),FUENTE_DIFICULTAD_25,BLANCO_CREMA)
    mostrar_texto(pantalla,f"Puntos por equivocacion: {datos_juego.get("puntos_perdidos")}",(CENTRO_X*0.5,CENTRO_Y*0.1),FUENTE_DIFICULTAD_25,BLANCO_CREMA)
    mostrar_texto(pantalla,f"Vidas: {datos_juego.get("vida_maxima")}",(CENTRO_X*1.5, CENTRO_Y*0.1),FUENTE_DIFICULTAD_25,BLANCO_CREMA)

def administrar_dificultad(pantalla:pygame.Surface,boton_facil:dict,boton_normal:dict,boton_dificil:dict,boton_personalizado:dict,boton_volver:dict,datos_juego:dict,pos_mouse:tuple) -> str:
    """La funcion administra los eventos ocurridos en la ventana de "Dificultad", usando los botones, las interacciones y datos del jugador que recibe
    con los cuales modifica datos_juego cambiando ciertos elementos de la partida actual, ya sean vidas, puntos ganados/perdidos o tiempo limite.

    Args:
        pantalla (pygame.Surface): Superficie actual donde se muestran los datos recibidos y suceden las interacciones del usuario.
        boton_facil (dict): Boton que modifica los datos de la partida en base a la dificultad que representa.
        boton_normal (dict): Boton que modifica los datos de la partida en base a la dificultad que representa.
        boton_dificil (dict): Boton que modifica los datos de la partida en base a la dificultad que representa.
        boton_personalizado (dict): Boton que permite al usuario modificar hasta ciertos limites distintos factores de la partida.
        boton_volver (dict): Boton que modifica la ventana actual por la del Menu, retornando a la misma.
        datos_juego (dict): Datos de la partida actual que esta funcion recibe y modifica basado en las interacciones del usuario.
        pos_mouse (tuple): Posicion donde el mouse realiza un click(usado para la activacion de los distintos botones).

    Returns:
        str: Retorna la ventana actual ya sea dificultad o menu.
    """    
    ventana = "dificultad" 
    global bandera
    if boton_facil["rectangulo"].collidepoint(pos_mouse):
        SONIDO_SELECCIONAR.play()
        datos_juego["vida_maxima"] = 5
        datos_juego["cantidad_vidas"] = datos_juego["vida_maxima"]
        datos_juego["dificultad"] = "facil"
        datos_juego["tiempo_restante"] = 45
        datos_juego["tiempo_limite"] = 45
        datos_juego["puntos_ganados"] = 75
        datos_juego["puntos_perdidos"] = -15
        bandera = False
    elif boton_normal["rectangulo"].collidepoint(pos_mouse):
        SONIDO_SELECCIONAR.play()
        datos_juego["vida_maxima"] = 3
        datos_juego["cantidad_vidas"] = datos_juego["vida_maxima"]
        datos_juego["dificultad"] = "normal"
        datos_juego["tiempo_restante"] = 30
        datos_juego["tiempo_limite"] = 30
        datos_juego["puntos_ganados"] = 100
        datos_juego["puntos_perdidos"] = -25
        bandera = False
    elif boton_dificil["rectangulo"].collidepoint(pos_mouse):
        SONIDO_SELECCIONAR.play()
        datos_juego["vida_maxima"] = 1
        datos_juego["cantidad_vidas"] = datos_juego["vida_maxima"]
        datos_juego["dificultad"] = "dificil"
        datos_juego["puntos_ganados"] = 150
        datos_juego["puntos_perdidos"] = -50
        datos_juego["tiempo_restante"] = 15
        datos_juego["tiempo_limite"] = 15
        bandera = False
    elif boton_personalizado["rectangulo"].collidepoint(pos_mouse):
        datos_juego["dificultad"] = "personalizado"
        SONIDO_SELECCIONAR.play()
        print(datos_juego)
        bandera = True

    elif subir_vida["rectangulo"].collidepoint(pos_mouse) and bandera == True:
        if datos_juego["vida_maxima"] < 100 and bandera == True:
            datos_juego["vida_maxima"] += 1
            datos_juego["cantidad_vidas"] = datos_juego["vida_maxima"]
            SONIDO_CLICK.play()
        else:
            SONIDO_ERROR.play()

    elif bajar_vida["rectangulo"].collidepoint(pos_mouse) and bandera == True:
        if datos_juego["vida_maxima"] > 1 and bandera == True:
            datos_juego["vida_maxima"] -= 1
            datos_juego["cantidad_vidas"] = datos_juego["vida_maxima"]
            SONIDO_CLICK.play()
        else: 
            SONIDO_ERROR.play()

    elif subir_tiempo["rectangulo"].collidepoint(pos_mouse) and bandera == True:
        if datos_juego["tiempo_limite"] < 100 and bandera == True:
            datos_juego["tiempo_limite"] += 1
            SONIDO_CLICK.play()
            datos_juego["tiempo_restante"] = datos_juego["tiempo_limite"]
        else:
            SONIDO_ERROR.play()
            
    elif bajar_tiempo["rectangulo"].collidepoint(pos_mouse) and bandera == True:
        if datos_juego["tiempo_limite"] > 1 and bandera == True:
            datos_juego["tiempo_limite"] -= 1
            datos_juego["tiempo_restante"] = datos_juego["tiempo_limite"]
            SONIDO_CLICK.play()
        else: 
            SONIDO_ERROR.play()

    elif puntos_ganados_subir["rectangulo"].collidepoint(pos_mouse) and bandera == True:
        if datos_juego["puntos_ganados"] > 1:
            datos_juego["puntos_ganados"] += 25
            SONIDO_CLICK.play()
        else: 
            SONIDO_ERROR.play()
            
    elif puntos_ganados_bajar["rectangulo"].collidepoint(pos_mouse) and bandera == True:
        if datos_juego["puntos_ganados"] > 25:
            datos_juego["puntos_ganados"] -= 25
            SONIDO_CLICK.play()
        else: 
            SONIDO_ERROR.play()

    elif puntos_perdidos_subir["rectangulo"].collidepoint(pos_mouse) and bandera == True:
        if datos_juego["puntos_perdidos"] < 0:
            datos_juego["puntos_perdidos"] += 25
            SONIDO_CLICK.play()
        else:
            SONIDO_ERROR.play()

    elif puntos_perdidos_bajar["rectangulo"].collidepoint(pos_mouse) and bandera == True:
        if datos_juego["puntos_perdidos"] > -500:
            datos_juego["puntos_perdidos"] -= 25
            SONIDO_CLICK.play()
        else:
            SONIDO_ERROR.play()

    elif boton_volver["rectangulo"].collidepoint(pos_mouse):
        SONIDO_CLICK.play()
        ventana = "menu"
        
    return ventana                 

def dibujar_elementos(pantalla:pygame.Surface,boton_facil:dict,boton_normal:dict,boton_dificil:dict,boton_personalizado:dict,boton_volver:dict,datos_juego:dict) -> None:
    """Funcion que dibuja en una superficie los botones que administran la dificultad de la partida.

    Args:
        pantalla (pygame.Surface): Superficie donde se dibujaran los distintos datos recibidos (Botones y datos_juego).
        boton_facil (dict): Boton que modifica la dificultad de la partida a Facil.
        boton_normal (dict): Boton que modifica la dificultad de la partida a Normal.
        boton_dificil (dict): Boton que modifica la dificultad de la partida a Dificil.
        boton_personalizado (dict): Boton que da la posibilidad al usuario de modificar la partida hasta cierto punto.
        boton_volver (dict): Boton que devuelve al menu principal.
        datos_juego (dict): Datos del jugador/partida actual.
    """    
    pantalla.blit(fondo_ajustes, (0, 0))
    pantalla.blit(boton_facil["superficie"],boton_facil["rectangulo"])
    pantalla.blit(boton_normal["superficie"],boton_normal["rectangulo"])
    pantalla.blit(boton_dificil["superficie"],boton_dificil["rectangulo"])
    pantalla.blit(boton_personalizado["superficie"],boton_personalizado["rectangulo"])
    pantalla.blit(boton_volver["superficie"],boton_volver["rectangulo"])
    # mostrar_texto(pantalla,"Facil",(CENTRO_X*0.5,CENTRO_Y*1.3),FUENTE_ARIAL_50,COLOR_NEGRO)
    # mostrar_texto(pantalla,"Normal",(CENTRO_X*0.5,CENTRO_Y*1.05),FUENTE_ARIAL_50,COLOR_NEGRO)
    # mostrar_texto(pantalla,"Dificil",(CENTRO_X*0.5,CENTRO_Y*0.8),FUENTE_ARIAL_50,COLOR_NEGRO)
    # mostrar_texto(pantalla,"Personalizado",(CENTRO_X*0.5,CENTRO_Y*0.55),FUENTE_ARIAL_50,COLOR_NEGRO)

def mostrar_dificultad(pantalla:pygame.Surface,cola_eventos:list[pygame.event.Event],datos_juego:dict) -> str:
    """Funcion que administra los eventos ocurridos en la ventana de "Dificultad" mediante la interaccion del usuario pudiendo llamar otras
    funcines especificas si asi el usuario lo solicita.

    Args:
        pantalla (pygame.Surface): Superficie donde se desarrollan los eventos(interacciones del usuario).
        cola_eventos (list[pygame.event.Event]): Eventos capturados en el bucle actual del juego.
        datos_juego (dict): Datos de la partida actual.

    Returns:
        str: Retorna la ventana actual, ya sea "dificultad" o "menu".
    """    
    ventana = "dificultad"
    
    for evento in cola_eventos:
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            ventana = administrar_dificultad(pantalla,boton_facil,boton_normal,boton_dificil,boton_personalizado,boton_volver,datos_juego,evento.pos)
    
    dibujar_elementos(pantalla,boton_facil,boton_normal,boton_dificil,boton_personalizado,boton_volver,datos_juego)
    if bandera == True:
        mostrar_datos_personalizados(pantalla,datos_juego)
    else:
        pass
    mostrar_datos_dificultad(pantalla,datos_juego)
    return ventana

def mostrar_datos_personalizados(pantalla:pygame.Surface,datos_juego:dict):
    """Funcion que plasma en pantalla opciones nuevas para modificaciones especificas de la partida actual
    (Vidas, tiempo, puntos ganados, puntos perdidos) correspondientes a la dificultad "Personalizado".

    Args:
        pantalla (pygame.Surface): Superficie donde se mostraran las nuevas opciones
        datos_juego (dict): Datos actuales de la partida.
    """
    mostrar_texto(pantalla,"Vidas:",(inicio_x*0.9, pos_y*0.9),FUENTE_DIFICULTAD_25,BLANCO_CREMA)
    pantalla.blit(subir_vida["superficie"], subir_vida["rectangulo"])
    pantalla.blit(bajar_vida["superficie"], bajar_vida["rectangulo"])

    mostrar_texto(pantalla,"Tiempo",(inicio_x*1.3, pos_y*0.9),FUENTE_DIFICULTAD_25,BLANCO_CREMA)
    pantalla.blit(subir_tiempo["superficie"], subir_tiempo["rectangulo"])
    pantalla.blit(bajar_tiempo["superficie"], bajar_tiempo["rectangulo"])

    mostrar_texto(pantalla,"Puntos ganados:",(inicio_x*1.6, pos_y*0.9),FUENTE_DIFICULTAD_25,BLANCO_CREMA)
    pantalla.blit(puntos_ganados_subir["superficie"], puntos_ganados_subir["rectangulo"])
    pantalla.blit(puntos_ganados_bajar["superficie"], puntos_ganados_bajar["rectangulo"])

    mostrar_texto(pantalla,"Puntos perdidos:",(inicio_x*1.9, pos_y*0.9),FUENTE_DIFICULTAD_25,BLANCO_CREMA)
    pantalla.blit(puntos_perdidos_subir["superficie"], puntos_perdidos_subir["rectangulo"])
    pantalla.blit(puntos_perdidos_bajar["superficie"], puntos_perdidos_bajar["rectangulo"])

