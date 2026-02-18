import pygame
from Constantes import *
from Funciones import *

pygame.init()
auxiliar_volumen = 0
bandera = True
textura_mute = textura_mute_off
texto_mute = "Mute: Off"


fondo_ajustes = pygame.transform.scale(pygame.image.load(fondo_ajustes),PANTALLA)
boton_suma = crear_elemento_juego(textura_mas,60,60,CENTRO_X*1.25,CENTRO_Y,"topleft")
boton_resta = crear_elemento_juego(textura_menos,60,60,CENTRO_X*0.75,CENTRO_Y,"topleft")
boton_volver = crear_elemento_juego(textura_volver,200,150,15,15,"topleft")
boton_mute = crear_elemento_juego(textura_mute,60,60,CENTRO_X*0.75,CENTRO_Y*0.75,"topleft")

def administrar_botones(boton_suma:dict,boton_resta:dict,boton_mute:dict,boton_volver:dict,datos_juego:dict,pos_mouse:tuple) -> str:
    """
        La funcion administra los efectos de la colision con cada boton que recibe, ya sea modificar el volumen, mutearlo o volver al menu principal.

    Args:
        boton_suma (dict): Recibe el boton creado previamente con la funcion "crear_elemento_juego".
        boton_resta (dict): Recibe el boton creado previamente con la funcion "crear_elemento_juego".
        boton_volver (dict): Recibe el boton creado previamente con la funcion "crear_elemento_juego".
        datos_juego (dict): Recibe los datos de la partida actual del jugador(En este caso especifico el volumen de la musica).
        pos_mouse (tuple): Recibe la interaccion del usuario con los botones nombrados anteriormente.

    Returns:
        str: La funcion retorna la ventana de juego que debe mostrarse, puede ser la de ajustes o el menu en caso de tocar el boton volver.
    """
    global bandera, auxiliar_volumen, textura_mute, texto_mute
    ventana = "ajustes"
    vol_musica = datos_juego.get("volumen_musica",0)
    
    if boton_suma["rectangulo"].collidepoint(pos_mouse):
        if vol_musica <= 95 and bandera == True:
            datos_juego["volumen_musica"] += 5
            vol_musica += 5
            pygame.mixer.music.set_volume(vol_musica / 100)
            SONIDO_CLICK.play()
        else:
            SONIDO_ERROR.play()
    elif boton_resta["rectangulo"].collidepoint(pos_mouse):
        if vol_musica > 0 and bandera == True:
            datos_juego["volumen_musica"] -= 5
            vol_musica -= 5
            pygame.mixer.music.set_volume(vol_musica / 100)
            SONIDO_CLICK.play()
        else: 
            SONIDO_ERROR.play()
    elif boton_mute["rectangulo"].collidepoint(pos_mouse):
        if bandera == True:
            auxiliar_volumen = vol_musica 
            vol_musica = 0
            datos_juego["volumen_musica"] = 0
            pygame.mixer.music.set_volume(vol_musica / 100)
            bandera = False
            SONIDO_CLICK.play()
            textura_mute = textura_mute_on
            boton_mute = crear_elemento_juego(textura_mute, 60, 60, CENTRO_X*0.75, CENTRO_Y*0.75,"topleft")
            texto_mute = "Mute: On"
        else:
            datos_juego["volumen_musica"] = auxiliar_volumen
            vol_musica = auxiliar_volumen
            pygame.mixer.music.set_volume(vol_musica / 100)
            bandera = True
            SONIDO_CLICK.play()
            textura_mute = textura_mute_off
            boton_mute = crear_elemento_juego(textura_mute, 60, 60, CENTRO_X*0.75, CENTRO_Y*0.75,"topleft")
            texto_mute = "Mute: Off"

    elif boton_volver["rectangulo"].collidepoint(pos_mouse):
        SONIDO_CLICK.play()
        ventana = "menu"
        
    return ventana

def dibujar_elementos(pantalla:pygame.Surface,boton_suma:dict,boton_resta:dict,boton_volver:dict,boton_mute:dict,datos_juego:dict) -> None:
    """La funcion dibuja en pantalla los botones que recibe y texto proveniente de los datos del jugador (en este caso el volumen de 
    la musica de la partida actual).

    Args:
        pantalla (pygame.Surface): Recibe la superficie principal donde se dibujara todos los demas elementos que recibe la funcion.
        boton_suma (dict): Recibe el boton creado previamente con la funcion "crear_elemento_juego".
        boton_resta (dict): Recibe el boton creado previamente con la funcion "crear_elemento_juego".
        boton_volver (dict): Recibe el boton creado previamente con la funcion "crear_elemento_juego".
        boton_mute (dict): Recibe el boton creado previamente con la funcion "crear_elemento_juego".
        datos_juego (dict): Recibe los datos del jugador para mostrar en pantalla el volumen de la partida actual.
    """    
    pantalla.blit(fondo_ajustes, (0, 0))
    pantalla.blit(boton_suma["superficie"],boton_suma["rectangulo"])
    pantalla.blit(boton_resta["superficie"],boton_resta["rectangulo"])
    pantalla.blit(boton_volver["superficie"],boton_volver["rectangulo"])
    pantalla.blit(boton_mute["superficie"],boton_mute["rectangulo"])
    mostrar_texto(pantalla,texto_mute,(CENTRO_X,CENTRO_Y*0.75),FUENTE_DIFICULTAD_25,BLANCO_CREMA)
    mostrar_texto(pantalla,f"{datos_juego.get("volumen_musica",0)} %",(CENTRO_X,CENTRO_Y),FUENTE_DIFICULTAD_25,BLANCO_CREMA)

def mostrar_ajustes(pantalla:pygame.Surface,cola_eventos:list[pygame.event.Event],datos_juego:dict) -> str:
    """La funcion gestiona los eventos que ocurren en la ventana de ajustes mediante las interacciones del usuario con los botones de la misma.

    Args:
        pantalla (pygame.Surface): Recibe la superficie principal donde se muestran los elementos del menu de ajustes.
        cola_eventos (list[pygame.event.Event]): Recibe la lista de eventos que ocurren en el bucle principal del juego.
        datos_juego (dict): Recibe el diccionario con los datos del jugador.

    Returns:
        str: Devuelve la ventana que debe mostrarse(Ajustes o Menu).
    """    
    ventana = "ajustes"
    
    for evento in cola_eventos:
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            ventana = administrar_botones(boton_suma,boton_resta,boton_mute,boton_volver,datos_juego,evento.pos)
    
    dibujar_elementos(pantalla,boton_suma,boton_resta,boton_volver,boton_mute,datos_juego)

    return ventana
    