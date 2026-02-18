import pygame
from Constantes import *
from Funciones import *

pygame.init()

def guardar_partida(datos_juego:dict):
    """Funcion encargada de guardar los datos de la partida actual en un archivo.

    Args:
        datos_juego (dict): Recibe los datos de la partida actual.
    """    
    archivo = "partidas.json"

    if os.path.exists(archivo):
        with open(archivo, "r", encoding="utf-8") as f:
            datos = json.load(f)
    else:
        datos = {"partidas": []}

    nueva_partida = {
        "nombre": datos_juego["nombre"],
        "puntaje": datos_juego["puntuacion"],
        "fecha": time.strftime("%Y-%m-%d %H:%M")
    }

    datos["partidas"].append(nueva_partida)

    with open(archivo, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)

def mostrar_game_over(pantalla:pygame.Surface,cola_eventos:list[pygame.event.Event],datos_juego:dict) -> str:
    """Funcion encargada de mostrar la ventana de "Game over" darle al usuario la oportunidad de ver su puntaje y dejar su nombre anotado para el Ranking.

    Args:
        pantalla (pygame.Surface): Superficie donde se dibujan los elementos de la pestaña "Game Over"
        cola_eventos (list[pygame.event.Event]): Eventos desarrollados en la pestaña "Game Over".
        datos_juego (dict): Recibe los datos de la partida.

    Returns:
        str: Retorna la pestaña actual o el Menu principal dependiendo la interaccion con el mismo.
    """    
    game_over = pygame.image.load("texturas/GAME OVER.png")
    datos_juego["bandera_texto"] = not datos_juego["bandera_texto"]
    ventana = "terminado"
    cuadro_texto = crear_elemento_juego("texturas/textura_respuesta.png",300,50,CENTRO_X*0.8,CENTRO_Y*1.55)
    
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
            mostrar_texto(cuadro_texto["superficie"],f"{datos_juego.get("nombre","")}|",(10,10),FUENTE_ARIAL_30,COLOR_NEGRO)
        else:
            mostrar_texto(cuadro_texto["superficie"],f"{datos_juego.get("nombre","")}",(10,10),FUENTE_ARIAL_30,COLOR_NEGRO)
    else:
        mostrar_texto(cuadro_texto["superficie"],f"Ingrese su nombre: ",(25,10),FUENTE_ARIAL_25,"#6F6B6B")
    
    pantalla.blit(cuadro_texto["superficie"],cuadro_texto["rectangulo"])
    
    return ventana
