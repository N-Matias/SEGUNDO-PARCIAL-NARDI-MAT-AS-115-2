import pygame
from Constantes import *
from Funciones import *

pygame.init()

fondo_ajustes = pygame.transform.scale(pygame.image.load("texturas/fondo_ajustes.jpg"),PANTALLA)
boton_facil = crear_elemento_juego("texturas/Facil.png",60,60,CENTRO_X,CENTRO_Y*1.5,"topleft")
boton_normal = crear_elemento_juego("texturas/Normal.png",60,60,CENTRO_X,CENTRO_Y*1.25,"topleft")
boton_dificil = crear_elemento_juego("texturas/Dificil.png",60,60,CENTRO_X,CENTRO_Y,"topleft")
boton_personalizado = crear_elemento_juego("texturas/Personalizado.png",60,60,CENTRO_X,CENTRO_Y*0.75,"topleft")
boton_volver = crear_elemento_juego("texturas/textura_respuesta.png",100,40,10,10,"topleft")

def administrar_dificultad(boton_facil:dict,boton_normal:dict,boton_dificil:dict,boton_personalizado:dict,boton_volver:dict,datos_juego:dict,pos_mouse:tuple) -> str:
    ventana = "dificultad" 

    if boton_facil["rectangulo"].collidepoint(pos_mouse):
        SONIDO_SELECCIONAR.play()
        datos_juego["cantidad_vidas"] = 5
        datos_juego["dificultad"] = "facil"
        datos_juego["tiempo_restante"] = 45
        print(datos_juego)
    elif boton_normal["rectangulo"].collidepoint(pos_mouse):
        SONIDO_SELECCIONAR.play()
        datos_juego["cantidad_vidas"] = 3
        datos_juego["dificultad"] = "normal"
        PUNTUACION_ACIERTO = 100
        datos_juego["tiempo_restante"] = 30
        print(datos_juego)
    elif boton_dificil["rectangulo"].collidepoint(pos_mouse):
        SONIDO_SELECCIONAR.play()
        datos_juego["cantidad_vidas"] = 1
        datos_juego["dificultad"] = "dificil"
        PUNTUACION_ACIERTO = 150
        datos_juego["tiempo_restante"] = 15
        print(datos_juego)
    elif boton_personalizado["rectangulo"].collidepoint(pos_mouse):
        datos_juego["dificultad"] = "personalizado"
        SONIDO_SELECCIONAR.play()
        print(datos_juego)
    elif boton_volver["rectangulo"].collidepoint(pos_mouse):
        SONIDO_CLICK.play()
        ventana = "menu"
        
    return ventana                 

def dibujar_elementos(pantalla:pygame.Surface,boton_facil:dict,boton_normal:dict,boton_dificil:dict,boton_personalizado:dict,boton_volver:dict,datos_juego:dict) -> None:
    pantalla.blit(fondo_ajustes, (0, 0))
    pantalla.blit(boton_facil["superficie"],boton_facil["rectangulo"])
    pantalla.blit(boton_normal["superficie"],boton_normal["rectangulo"])
    pantalla.blit(boton_dificil["superficie"],boton_dificil["rectangulo"])
    pantalla.blit(boton_personalizado["superficie"],boton_personalizado["rectangulo"])
    pantalla.blit(boton_volver["superficie"],boton_volver["rectangulo"])
    mostrar_texto(pantalla,"Facil",(CENTRO_X*0.5,CENTRO_Y*1.5),FUENTE_ARIAL_50,COLOR_NEGRO)
    mostrar_texto(pantalla,"Normal",(CENTRO_X*0.5,CENTRO_Y*1.25),FUENTE_ARIAL_50,COLOR_NEGRO)
    mostrar_texto(pantalla,"Dificil",(CENTRO_X*0.5,CENTRO_Y),FUENTE_ARIAL_50,COLOR_NEGRO)
    mostrar_texto(pantalla,"Personalizado",(CENTRO_X*0.5,CENTRO_Y*0.75),FUENTE_ARIAL_50,COLOR_NEGRO)
    mostrar_texto(boton_volver["superficie"],"Volver",(5,5),FUENTE_ARIAL_20,COLOR_BLANCO) 

def mostrar_dificultad(pantalla:pygame.Surface,cola_eventos:list[pygame.event.Event],datos_juego:dict) -> str:
    ventana = "dificultad"
    
    for evento in cola_eventos:
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            ventana = administrar_dificultad(boton_facil,boton_normal,boton_dificil,boton_personalizado,boton_volver,datos_juego,evento.pos)
    
    dibujar_elementos(pantalla,boton_facil,boton_normal,boton_dificil,boton_personalizado,boton_volver,datos_juego)

    return ventana
