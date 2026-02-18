import random
import os
import time
from Constantes import *
import datetime
import pygame
import json

def mostrar_texto(surface, text, pos, font, color=pygame.Color('black')):
    """Funcion encargada de mostrar texto en pantalla.

    Args:
        surface (_type_): Superficie donde el texto es mostrado.
        text (_type_): El texto a mostrar.
        pos (_type_): Posicion en la que se muestra el texto.
        font (_type_): Tipografia del texto.
        color (_type_, optional): Color del texto, por defecto negro.
    """    
    words = [word.split(' ') for word in text.splitlines()]
    space = font.size(' ')[0]

    max_width = surface.get_width() - pos[0] - 20
    x, y = pos

    for line in words:
        for word in line:
            word_surface = font.render(word, True, color)
            word_width, word_height = word_surface.get_size()

            if x - pos[0] + word_width >= max_width:
                x = pos[0]
                y += word_height

            if word_width > max_width:
                for i in range(0, len(word), 15):
                    part = word[i:i+15]
                    part_surface = font.render(part, True, color)

                    if x - pos[0] + part_surface.get_width() >= max_width:
                        x = pos[0]
                        y += word_height

                    surface.blit(part_surface, (x, y))
                    y += word_height

                x = pos[0]
                continue

            surface.blit(word_surface, (x, y))
            x += word_width + space

        x = pos[0]
        y += word_height

def crear_datos_juego() -> dict:
    """Funcion encargada de la creacion de los datos de la partida actual.

    Returns:
        dict: Devuelve un diccionario con los datos de la partida actual.
    """    
    datos_juego = {
        "nombre":"",
        "tiempo_restante":TIEMPO_TOTAL,
        "tiempo_limite":TIEMPO_TOTAL,
        "puntuacion":0,
        "cantidad_vidas":CANTIDAD_VIDAS,
        "vida_maxima":CANTIDAD_VIDAS,
        "indice":0,
        "volumen_musica": 5,
        "bandera_texto":False,
        "dificultad":"normal",
        "vidas_perso": 1,
        "puntos_ganados": 100,
        "puntos_perdidos": -25, 
        "correctas_consecutivas": 0
    }
    
    return datos_juego
    

def obtener_pregunta_actual(datos_juego:dict,lista_preguntas:list) -> dict | None:
    """Funcion encargada de buscar en la lista de preguntas la pregunta actual mediante el indice proveido por "datos_juego".

    Args:
        datos_juego (dict): Con esto recibe el indice de la pregunta.
        lista_preguntas (list): Busca en la lista la pregunta dueña del indice actual.

    Returns:
        dict | None: Retorna la pregunta o None.
    """    
    if type(datos_juego) == dict and type(lista_preguntas) == list and len(lista_preguntas) > 0 and datos_juego.get("indice") != None:
        indice = datos_juego.get("indice")
        pregunta = lista_preguntas[indice]
    else:
        pregunta = None
        
    return pregunta    

def modificar_vida(datos_juego:dict,incremento:int) -> bool:
    """Funcion que añade vidas al jugador.

    Args:
        datos_juego (dict): Recibe la cantidad de vidas del jugador.
        incremento (int): Recibe la cantidad de vidas a agregar.

    Returns:
        bool: En caso de que los datos recibidos sean validos devuelve True, si no, False.
    """    
    if type(datos_juego) == dict and datos_juego.get("cantidad_vidas") != None:
        retorno = True
        datos_juego["cantidad_vidas"] += incremento
    else:
        retorno = False
        
    return retorno

def modificar_puntuacion(datos_juego:dict,incremento:int) -> bool:
    """Funcion que modifica la puntuacion del jugador.

    Args:
        datos_juego (dict): Recibe la puntuacion actual del jugador.
        incremento (int): Recibe la cantidad de puntos a agregar.

    Returns:
        bool: En caso de que los datos recibidos sean validos devuelve True, si no, False.
    """    
    if type(datos_juego) == dict and datos_juego.get("puntuacion") != None:
        retorno = True
        datos_juego["puntuacion"] += incremento
    else:
        retorno = False
        
    return retorno

def verificar_respuesta(pregunta_actual:dict, datos_juego:dict, respuesta:int):
    """Funcion que verifica si la respuesta dada por el usuario es correcta y actualiza los datos de la partida segun corresponda(Puntuacion, 
    cantidad de respuestas correctas consecutivas).

    Args:
        pregunta_actual (dict): Recibe la pregunta actual y la respuesta_correcta de la misma.
        datos_juego (dict): Recibe la cantidad de puntos a agregar o disminuir al jugador y la cantidad de veces que se contesto correctamente.
        respuesta (int): Recibe la respuesta dada por el usuario a comparar con la correcta.

    Returns:
        _type_: Puede retornar los string "correcta", "incorrecta", "doble_chance" usados en otras funciones para la activacion de bonus.
    """    
    from Juego import estado_powerups
    resta = datos_juego.get("puntos_perdidos")
    suma = datos_juego.get("puntos_ganados")

    if pregunta_actual is None or pregunta_actual.get("respuesta_correcta") is None:
        return False

    if respuesta == pregunta_actual["respuesta_correcta"]:
        if estado_powerups.get("x2", False):
            suma *= 2
            estado_powerups["x2"] = False

        datos_juego["correctas_consecutivas"] += 1
        if datos_juego["correctas_consecutivas"] == 5:
            modificar_vida(datos_juego, 1)
            datos_juego["correctas_consecutivas"] = 0

        modificar_puntuacion(datos_juego, suma)
        return "correcta"

    else:
        if estado_powerups.get("doble_chance", False):
            estado_powerups["doble_chance"] = False
            return "doble_chance"
        else:
            datos_juego["correctas_consecutivas"] = 0
            modificar_puntuacion(datos_juego, resta)
            modificar_vida(datos_juego, -1)
            return "incorrecta"

def pasar_pregunta(datos_juego:dict,lista_preguntas:list) -> bool:
    """Funcion encargada de pasar a la pregunta siguiente mediante los indices proveidos por "datos_juego".

    Args:
        datos_juego (dict): Diccionario que contiene los datos de la partida incluido el indice de la pregunta actual.
        lista_preguntas (list): Lista con las preguntas.

    Returns:
        bool: Si datos juego no es diccionario o indice es None devuelve False, en caso contrario devuelve True.
    """    
    if type(datos_juego) == dict and datos_juego.get("indice") != None:
        retorno = True
        datos_juego["indice"] += 1
        verificar_indice(datos_juego,lista_preguntas)
    else:
        retorno = False 
        
    return retorno

def repetir_pregunta(datos_juego:dict,lista_preguntas:list) -> bool:
    """Funcion encargada de reproducir la pregunta actual sin modificar el indice ni pasar a la pregunta siguiente.

    Args:
        datos_juego (dict): Recibe el indice de la pregunta actual.
        lista_preguntas (list): Recibe la lista de preguntas

    Returns:
        bool: Si datos juego no es diccionario o indice es None devuelve False, en caso contrario devuelve True.
    """    
    if type(datos_juego) == dict and datos_juego.get("indice") != None:
        retorno = True
        verificar_indice(datos_juego,lista_preguntas)
    else:
        retorno = False 
        
    return retorno

def verificar_indice(datos_juego:dict,lista_preguntas:list) -> None:
    """Funcion que verifica el indice, en caso de que el indice sea igual al total de la lista de preguntas reinicia el indice de datos_juego
     y llama a una funcion que mezcla la lista nuevamente.

    Args:
        datos_juego (dict): Datos de la partida actual (especificamente el indice de la pregunta).
        lista_preguntas (list): Lista con las preguntas del juego.
    """    
    if datos_juego["indice"] == len(lista_preguntas):
        datos_juego["indice"] = 0
        mezclar_lista(lista_preguntas)
        
def mezclar_lista(lista_preguntas:dict) -> bool:
    """Funcion que mezcla la lista de preguntas.

    Args:
        lista_preguntas (dict): _description_

    Returns:
        bool: Si lista de preguntas es una "list" devuelve True, en caso que no, devuelve false.
    """    
    if type(lista_preguntas) == list and len(lista_preguntas):
        retorno = True
        random.shuffle(lista_preguntas)
    else:
        retorno = False
    
    return retorno

def reiniciar_estadisticas(datos_juego:dict) -> bool:
    """Funcion que recibe los datos de la partida y reinicia los necesarios para empezar una nueva partida manteniendo la dificultad

    Args:
        datos_juego (dict): Datos de la partida.

    Returns:
        bool: Si datos_juego es un diccionario devuelve True, si no, False.
    """    
    if type(datos_juego) == dict:
        retorno = True
        datos_juego.update({
            "nombre":"",
            "tiempo_restante":datos_juego["tiempo_limite"],
            "puntuacion":0,
            "cantidad_vidas":datos_juego["vida_maxima"],
            "indice":0,
            "bandera_texto":False,
            "correctas_consecutivas": 0
        })
    else:
        retorno = False
    
    return retorno

def reiniciar_powerups(estado_powerups:dict, contador: dict) -> bool:
    """Funcion encargada de reiniciar los botones de power_ups de una partida a otra

    Args:
        estado_powerups (dict): Estado actual de los powerups(si fueron usados o no).
        contador (dict): Auxiliar para el funcionamiento de los powerups.

    Returns:
        bool: Si contador y estado_powerups son diccionario devuelve True, si no, False
    """    
    if type(estado_powerups) == dict and type(contador) == dict:
        retorno = True
        estado_powerups.update({
           "bomba": False,
            "x2": False,
            "doble_chance": False,
            "pasar": False})
        contador.update({
            "0": False,  # bomba
            "1": False,  # x2
            "2": False,  # doble_chance
            "3": False   # pasar 
            })
    else:
        retorno = False
    
    return retorno

# def reiniciar_estadisticas_auxiliar(datos_juego:dict) -> bool:
#     if type(datos_juego) == dict:
#         retorno = True
#         datos_juego.update({
#             "nombre":"",
#             "puntuacion":0,
#             "indice":0,
#             "bandera_texto":False,
#             "correctas_consecutivas": 0
#         })
#     else:
#         retorno = False
    
#     return retorno

# def terminar_juego(datos_juego:dict) -> bool:
#     """_summary_

#     Args:
#         datos_juego (dict): _description_

#     Returns:
#         bool: _description_
#     """    
#     if type(datos_juego) == dict:
#         print("GAME OVER\n")
#         datos_juego["nombre"] = input("Ingrese su nombre: ")
#         mostrar_resultados(datos_juego)
#         reiniciar_estadisticas(datos_juego)
#         retorno = True
#     else:
#         retorno = False

#     return retorno
        
# def mostrar_resultados(datos_juego:dict) -> bool:
#     if type(datos_juego) == dict:
#         retorno = True
#         print(f"PARTIDA FINALIZADA EL DIA: {datetime.datetime.now()}")
#         print(f"NOMBRE: {datos_juego.get("nombre","No encontrado")}")
#         print(f"PUNTUACION TOTAL: {datos_juego.get("puntuacion","No encontrado")} PUNTOS")
#     else:
#         retorno = False
        
#     return retorno

# def actualizar_tiempo(tiempo_inicio:float,tiempo_actual:float,datos_juego:dict) -> bool:
#     if type(datos_juego) == dict:
#         retorno = True
#         while datos_juego > 0:
#             tiempo_transcurrido = int(tiempo_actual - tiempo_inicio)
#             datos_juego["tiempo_restante"] = TIEMPO_TOTAL - tiempo_transcurrido
#     else:
#         retorno = False
        
#     return retorno
    
#Elementos del juego

def crear_elemento_juego(textura: str,ancho_elemento: int,alto_elemento: int,x: int,y: int,modo_posicion: str = "center") -> dict | None:

    if not os.path.exists(textura):
        return None

    elemento_juego = {}

    superficie = pygame.image.load(textura)
    superficie = pygame.transform.scale(superficie, (ancho_elemento, alto_elemento))

    rect = superficie.get_rect()

    if hasattr(rect, modo_posicion):
        setattr(rect, modo_posicion, (x, y))
    else:
        raise ValueError(f"Modo de posicion '{modo_posicion}' no válido")

    elemento_juego["superficie"] = superficie
    elemento_juego["rectangulo"] = rect

    return elemento_juego

def mostrar_datos_juego_pygame(pantalla:pygame.Surface,datos_juego:dict):

    mostrar_texto(pantalla,f"Tiempo restante: {datos_juego.get("tiempo_restante")} s",(CENTRO_X,CENTRO_Y*0.1),FUENTE_ARIAL_20)
    mostrar_texto(pantalla,f"Puntuacion: {datos_juego.get("puntuacion")}",(CENTRO_X*0.5,CENTRO_Y*0.1),FUENTE_ARIAL_20)
    mostrar_texto(pantalla,f"Vidas: {datos_juego.get("cantidad_vidas")}",(CENTRO_X*1.5, CENTRO_Y*0.1),FUENTE_ARIAL_20)

def crear_lista_botones(textura:str,x:int,y:int,cantidad_botones:int) -> list:
    lista_botones = []

    for i in range(cantidad_botones):
        boton = crear_elemento_juego(textura,ANCHO_BOTON,ALTO_BOTON,x,y)
        lista_botones.append(boton)
        y += 85
    
    return lista_botones


#________________________________________________________________________________________________________________________________________________
#Preguntas

def crear_lista_respuestas(textura:str,x:int,y:int,cantidad_respuestas:int) -> list:

    lista_respuestas = []

    for i in range(cantidad_respuestas):
        cuadro_respuesta = crear_elemento_juego(textura,ANCHO_RESPUESTA,ALTO_RESPUESTA,x,y)
        lista_respuestas.append(cuadro_respuesta)
        y += 70

    for r in lista_respuestas:
        r["eliminada"] = False
    return lista_respuestas

def responder_pregunta_pygame(lista_respuestas:list, pos_click:tuple, sonido:pygame.mixer.Sound,
                               datos_juego:dict, lista_preguntas:list, pregunta_actual:dict) -> bool:
    from Juego import estado_powerups, contador

    for i in range(len(lista_respuestas)):
        if lista_respuestas[i]["rectangulo"].collidepoint(pos_click):
            sonido.play()
            respuesta = i + 1
            resultado = verificar_respuesta(pregunta_actual, datos_juego, respuesta)

            if resultado == "correcta":
                pasar_pregunta(datos_juego, lista_preguntas)

            elif resultado == "doble_chance":
                eliminar_incorrectas_auxiliar(respuesta, lista_respuestas)
                SONIDO_ERROR.play()
                contador["2"] = True
                return False

            else:
                pasar_pregunta(datos_juego, lista_preguntas)
                return False


def eliminar_incorrectas(pregunta_actual: dict, lista_respuestas: list):
    """Funcion encargada de eliminar respuestas incorrectas con el bonus "Bomba"

    Args:
        pregunta_actual (dict): Recibe la pregunta actual.
        lista_respuestas (list): Recibe la lista de respuestas.
    """    
    correcta = str(pregunta_actual["respuesta_correcta"])

    indices_incorrectos = [i for i in range(4) if str(i+1) != correcta]

    a_eliminar = random.sample(indices_incorrectos, 2)

    for indices in a_eliminar:
        lista_respuestas[indices]["eliminada"] = True


def eliminar_incorrectas_auxiliar(opcion_elegida, lista_respuestas: list):
    """Funcion encargada de eliminar respuestas incorrectas con el bonus "Doble_Chance"

    Args:
        pregunta_actual (dict): Recibe la pregunta actual.
        lista_respuestas (list): Recibe la lista de respuestas.
    """    
    opcion_elegida = opcion_elegida -1

    lista_respuestas[opcion_elegida]["eliminada"] = True

def mostrar_pregunta_pygame(pregunta_actual:dict,pantalla:pygame.Surface,cuadro_pregunta:dict,lista_respuestas:list) -> bool:
    """Funcion encargada de mostrar las preguntas en pantalla.

    Args:
        pregunta_actual (dict): Recibe la pregunta actual.
        pantalla (pygame.Surface): Recibe la superficie donde mostrara la pregunta.
        cuadro_pregunta (dict): Recibe la superficie donde colocara la pregunta
        lista_respuestas (list): Recibe la lista de respuestas a la pregunta.

    Returns:
        bool: Retorna True si el tipo de la pregunta actual es diccionario, False en caso contrario.
    """    
    from Juego import estado_powerups
    if type(pregunta_actual) == dict:
        
        if estado_powerups["bomba"] == True:
            eliminar_incorrectas(pregunta_actual,lista_respuestas)
            estado_powerups["bomba"] = False

        for respuesta in lista_respuestas:
            if respuesta.get("eliminada"):
                continue
        retorno = True
        mostrar_texto(cuadro_pregunta["superficie"],pregunta_actual.get("descripcion"),(20,20),FUENTE_ARIAL_30)
        pantalla.blit(cuadro_pregunta["superficie"],cuadro_pregunta["rectangulo"])
        textos_respuestas = [
        pregunta_actual.get("respuesta_1"),
        pregunta_actual.get("respuesta_2"),
        pregunta_actual.get("respuesta_3"),
        pregunta_actual.get("respuesta_4")
        ]

        for i, texto in enumerate(textos_respuestas):
            if lista_respuestas[i].get("eliminada", False):
                continue
            mostrar_texto(lista_respuestas[i]["superficie"], texto, (20,20), FUENTE_ARIAL_20)
            pantalla.blit(lista_respuestas[i]["superficie"], lista_respuestas[i]["rectangulo"])
        else:
            retorno = False
        
    return retorno

#________________________________________________________________________________________________________________________________________________
#Musica

def cambiar_musica_fondo(musica:str,datos_juego:dict) -> bool:
    """Funcion encargada de cambiar la musica de fondo.

    Args:
        musica (str): Recibe el path de la cancion a reproducir.
        datos_juego (dict): Recibe los datos de la partida (El volumen en este caso especifico).

    Returns:
        bool: Si el path a la musica existe retorna True, en caso que no retorna False.
    """    
    if os.path.exists(musica):
        retorno = True
        pygame.mixer.music.load(musica)
        volumen = datos_juego.get("volumen_musica")         
        pygame.mixer.music.set_volume(volumen / 100)#Espera un float entre 0 y 1
        pygame.mixer.music.play(-1)
    else:
        retorno = False
        
    return retorno

def detener_musica() -> None:
    """Funcion encargada de parar la musica actual.
    """    
    pygame.mixer.music.stop()
#________________________________________________________________________________________________________________________________________________
