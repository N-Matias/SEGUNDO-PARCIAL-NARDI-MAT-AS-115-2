import pygame
from Constantes import *
from Funciones import *

pygame.init()

def mostrar_game_over(pantalla:pygame.Surface,cola_eventos:list[pygame.event.Event],datos_juego:dict) -> str:
    game_over = pygame.image.load("texturas/GAME OVER.png")
    datos_juego["bandera_texto"] = not datos_juego["bandera_texto"]
    ventana = "terminado"
    cuadro_texto = crear_elemento_juego("texturas/textura_respuesta.png",300,50,150,275)
    
    for evento in cola_eventos:
        if evento.type == pygame.TEXTINPUT:
            datos_juego["nombre"] += evento.text

        elif evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_BACKSPACE:
                datos_juego["nombre"] = datos_juego["nombre"][:-1]

            elif evento.key == pygame.K_RETURN:
                largo = len(datos_juego["nombre"])

                if largo < 3 or largo > 15:
                    datos_juego["error"] = "El nombre debe tener entre 3 y 15 caracteres."
                else:
                    guardar_partida(datos_juego)
                    return "menu"
                                    
    
    pantalla.fill(COLOR_BLANCO)
    mostrar_texto(pantalla,f"Puntuacion: {datos_juego.get("puntuacion")}",(CENTRO_X,CENTRO_Y*1.5),FUENTE_ARIAL_50,COLOR_NEGRO)
    game_over_rect = game_over.get_rect()
    game_over_rect.center = (CENTRO_X,CENTRO_Y)
    pantalla.blit(game_over,game_over_rect)

    if len(datos_juego.get("nombre","")) > 0:
        if datos_juego["bandera_texto"]:
            mostrar_texto(cuadro_texto["superficie"],f"{datos_juego.get("nombre","")}|",(10,10),FUENTE_ARIAL_30,COLOR_BLANCO)
        else:
            mostrar_texto(cuadro_texto["superficie"],f"{datos_juego.get("nombre","")}",(10,10),FUENTE_ARIAL_30,COLOR_BLANCO)
    else:
        mostrar_texto(cuadro_texto["superficie"],f"Ingrese su nombre: ",(10,10),FUENTE_ARIAL_25,"#6F6B6B")
    
    pantalla.blit(cuadro_texto["superficie"],cuadro_texto["rectangulo"])
    
    return ventana
