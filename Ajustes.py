import pygame
from Constantes import *
from Funciones import *

pygame.init()
auxiliar_volumen = 0
bandera = True
textura_mute = "texturas/mute.png"
texto_mute = "Mute: Off"


fondo_ajustes = pygame.transform.scale(pygame.image.load("texturas/fondo_ajustes.jpg"),PANTALLA)
boton_suma = crear_elemento_juego("texturas/mas.png",60,60,CENTRO_X*1.25,CENTRO_Y,"topleft")
boton_resta = crear_elemento_juego("texturas/menos.png",60,60,CENTRO_X*0.75,CENTRO_Y,"topleft")
boton_volver = crear_elemento_juego("texturas/textura_respuesta.png",100,40,10,10,"topleft")
boton_mute = crear_elemento_juego(textura_mute,60,60,CENTRO_X*0.75,CENTRO_Y*0.75,"topleft")
def administrar_botones(boton_suma:dict,boton_resta:dict,boton_volver:dict,datos_juego:dict,pos_mouse:tuple) -> str:
    global bandera, auxiliar_volumen, textura_mute, texto_mute, boton_mute
    ventana = "ajustes"
    vol_musica = datos_juego.get("volumen_musica",0)
    
    if boton_suma["rectangulo"].collidepoint(pos_mouse):
        if vol_musica <= 95 and bandera == True:
            datos_juego["volumen_musica"] += 5
            SONIDO_CLICK.play()
        else:
            SONIDO_ERROR.play()
    elif boton_resta["rectangulo"].collidepoint(pos_mouse):
        if vol_musica > 0 and bandera == True:
            datos_juego["volumen_musica"] -= 5
            SONIDO_CLICK.play()
        else: 
            SONIDO_ERROR.play()
    elif boton_mute["rectangulo"].collidepoint(pos_mouse):
        if bandera == True:
            auxiliar_volumen = datos_juego["volumen_musica"]
            datos_juego["volumen_musica"] = 0
            bandera = False
            SONIDO_CLICK.play()
            textura_mute = "texturas/mute_on.png"
            boton_mute = crear_elemento_juego(textura_mute, 60, 60, CENTRO_X*0.75, CENTRO_Y*0.75,"topleft")
            texto_mute = "Mute: On"
        else:
            datos_juego["volumen_musica"] = auxiliar_volumen
            bandera = True
            SONIDO_CLICK.play()
            textura_mute = "texturas/mute.png"
            boton_mute = crear_elemento_juego(textura_mute, 60, 60, CENTRO_X*0.75, CENTRO_Y*0.75,"topleft")
            texto_mute = "Mute: Off"

    elif boton_volver["rectangulo"].collidepoint(pos_mouse):
        SONIDO_CLICK.play()
        ventana = "menu"
        
    return ventana

def dibujar_elementos(pantalla:pygame.Surface,boton_suma:dict,boton_resta:dict,boton_volver:dict,boton_mute:dict,datos_juego:dict) -> None:
    pantalla.blit(fondo_ajustes, (0, 0))
    pantalla.blit(boton_suma["superficie"],boton_suma["rectangulo"])
    pantalla.blit(boton_resta["superficie"],boton_resta["rectangulo"])
    pantalla.blit(boton_volver["superficie"],boton_volver["rectangulo"])
    pantalla.blit(boton_mute["superficie"],boton_mute["rectangulo"])
    mostrar_texto(pantalla,texto_mute,(CENTRO_X,CENTRO_Y*0.75),FUENTE_ARIAL_50,COLOR_NEGRO)
    mostrar_texto(pantalla,f"{datos_juego.get("volumen_musica",0)} %",(CENTRO_X,CENTRO_Y),FUENTE_ARIAL_50,COLOR_NEGRO)
    mostrar_texto(boton_volver["superficie"],"Volver",(5,5),FUENTE_ARIAL_20,COLOR_BLANCO)        


def mostrar_ajustes(pantalla:pygame.Surface,cola_eventos:list[pygame.event.Event],datos_juego:dict) -> str:
    ventana = "ajustes"
    
    for evento in cola_eventos:
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            ventana = administrar_botones(boton_suma,boton_resta,boton_volver,datos_juego,evento.pos)
    
    dibujar_elementos(pantalla,boton_suma,boton_resta,boton_volver,boton_mute,datos_juego)

    return ventana
    