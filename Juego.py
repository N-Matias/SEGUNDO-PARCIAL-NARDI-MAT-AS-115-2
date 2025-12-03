import pygame
from Constantes import *
from Preguntas import *
from Funciones import *

pygame.init()
fondo_juego = pygame.transform.scale(pygame.image.load("texturas/fondo.jpg"),PANTALLA)
#boton_bomba = crear_elemento_juego("texturas/bomba.png",60,60,CENTRO_X*1.9,CENTRO_Y*1.5,"topleft")
boton_x2 = crear_elemento_juego("texturas/x2.jpg",100,100,CENTRO_X*1.9,CENTRO_Y*1.25,"topleft")
#boton_doble_chance = crear_elemento_juego("texturas/chance.png",60,60,CENTRO_X*1.9,CENTRO_Y,"topleft")
boton_pasar = crear_elemento_juego("texturas/pasar.png",60,60,CENTRO_X*1.9,CENTRO_Y*0.75,"topleft")
estado_powerups ={
"bomba": False,
"x2": False,
"doble_chance": False,
"pasar": False }
contador = {
    "0": False,
    "1": False,
    "2": False,
    "3": False
}

def mostrar_juego(pantalla:pygame.Surface,cola_eventos:list[pygame.event.Event],datos_juego:dict) -> str:
    ventana = "jugar"
    
    cuadro_pregunta = crear_elemento_juego("texturas/textura_pregunta.png",ANCHO_PREGUNTA,ALTO_PREGUNTA,CENTRO_X,CENTRO_Y*0.5)
    lista_respuestas = crear_lista_respuestas("texturas/textura_respuesta.png",CENTRO_X,CENTRO_Y,4)
    pregunta_actual = obtener_pregunta_actual(datos_juego,lista_preguntas)
    
    for evento in cola_eventos:
        if evento.type == pygame.MOUSEBUTTONDOWN:
            if evento.button == 1:
                power_ups(boton_x2,boton_pasar,evento.pos) # Si algo se rompe comentar este
                if estado_powerups["pasar"] == True:
                    estado_powerups["pasar"] = False
                    pasar_pregunta(datos_juego,lista_preguntas)    
                responder_pregunta_pygame(lista_respuestas,evento.pos,SONIDO_CLICK,datos_juego,lista_preguntas,pregunta_actual)
                pregunta_actual = obtener_pregunta_actual(datos_juego,lista_preguntas)
                cuadro_pregunta = crear_elemento_juego("texturas/textura_pregunta.png",ANCHO_PREGUNTA,ALTO_PREGUNTA,CENTRO_X,CENTRO_Y*0.5)
                lista_respuestas = crear_lista_respuestas("texturas/textura_respuesta.png",CENTRO_X,CENTRO_Y,4)
    
    if datos_juego.get("cantidad_vidas") == 0:
        ventana = "terminado"
    
    pantalla.blit(fondo_juego, (0, 0))
    mostrar_datos_juego_pygame(pantalla,datos_juego)
    mostrar_pregunta_pygame(pregunta_actual,pantalla,cuadro_pregunta,lista_respuestas)
    dibujar_elementos(pantalla,boton_x2,boton_pasar)#Si algo se rompe comentar este
    return ventana    



def power_ups(boton_x2:dict,boton_pasar:dict,pos_mouse:tuple) -> str:
    # if boton_bomba["rectangulo"].collidepoint(pos_mouse):
    #         if estado_powerups["bomba"] == False and contador["0"] <= False:
    #             SONIDO_SELECCIONAR.play()
    #             estado_powerups["bomba"] = True
    #             contador["0"] = True
    #         else:
    #             SONIDO_ERROR.play()

    if boton_x2["rectangulo"].collidepoint(pos_mouse):
        if estado_powerups["x2"] == False and contador["1"] == False:
            SONIDO_SELECCIONAR.play()
            estado_powerups["x2"] = True
            contador["1"] = True
        else:
            SONIDO_ERROR.play()

    # elif boton_doble_chance["rectangulo"].collidepoint(pos_mouse):
    #     if estado_powerups["doble_chance"] == False and contador["2"] <= False:
    #         SONIDO_SELECCIONAR.play()
    #         estado_powerups["doble_chance"] = True
    #         contador["2"] = True
    #     else:
    #         SONIDO_ERROR.play()  

    elif boton_pasar["rectangulo"].collidepoint(pos_mouse):  
        if estado_powerups["pasar"] == False and contador["3"] == False:  
            SONIDO_SELECCIONAR.play()
            estado_powerups["pasar"] = True
            contador["3"] = True
        else:
            SONIDO_ERROR.play()       

def dibujar_elementos(pantalla:pygame.Surface,boton_x2:dict,boton_pasar:dict) -> None:
    #pantalla.blit(boton_bomba["superficie"],boton_bomba["rectangulo"])
    pantalla.blit(boton_x2["superficie"],boton_x2["rectangulo"])
    #pantalla.blit(boton_doble_chance["superficie"],boton_doble_chance["rectangulo"])
    pantalla.blit(boton_pasar["superficie"],boton_pasar["rectangulo"])

