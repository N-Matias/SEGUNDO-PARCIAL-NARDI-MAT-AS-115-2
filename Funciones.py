import random
import os
import time
from Constantes import *
import datetime
import pygame
import json

def mostrar_texto(surface, text, pos, font, color=pygame.Color('black')):
    words = [word.split(' ') for word in text.splitlines()]  # 2D array where each row is a list of words.
    space = font.size(' ')[0]  # The width of a space.
    max_width, max_height = surface.get_size()
    x, y = pos
    for line in words:
        for word in line:
            word_surface = font.render(word, False, color)
            word_width, word_height = word_surface.get_size()
            if x + word_width >= max_width:
                x = pos[0]  # Reset the x.
                y += word_height  # Start on new row.
            surface.blit(word_surface, (x, y))
            x += word_width + space
        x = pos[0]  # Reset the x.
        y += word_height  # Start on new row.


#ESPECIFICA --> SOLO CONSOLA
def limpiar_consola():
    input("Ingrese cualquier boton para continuar...")
    os.system('cls') #WINDOWS

#ESPECIFICA --> SOLO CONSOLA
def pedir_numero_consola(mensaje:str,mensaje_error:str,minimo:int,maximo:int) -> int:
    numero_ingresado = int(input(mensaje))
    while numero_ingresado > maximo or numero_ingresado < minimo:
        numero_ingresado = int(input(mensaje_error))
    return numero_ingresado

#ESPECIFICA
#Todo lo que quieran que persista en el juego en diferentes ventanas lo guardan en los datos del juego
def crear_datos_juego() -> dict:
    datos_juego = {
        "nombre":"",
        "tiempo_restante":TIEMPO_TOTAL,
        "puntuacion":0,
        "cantidad_vidas":CANTIDAD_VIDAS,
        "indice":0,
        "volumen_musica": 30,
        "bandera_texto":False,
        "dificultad":"normal",
        "vidas_perso": 1,
        "puntos_perso": 0,
        "resta_puntos_perso": 0, 
        "correctas_consecutivas": 0
    }
    
    return datos_juego

#ESPECIFICA
def mostrar_pregunta_consola(pregunta_actual:dict) -> bool:
    if type(pregunta_actual) == dict:
        retorno = True
        print(f"{pregunta_actual.get("descripcion","Dato no encontrado")}\n")
        print(f"1.{pregunta_actual.get("respuesta_1","Dato no encontrado")}")
        print(f"2.{pregunta_actual.get("respuesta_2","Dato no encontrado")}")
        print(f"3.{pregunta_actual.get("respuesta_3","Dato no encontrado")}")
        print(f"4.{pregunta_actual.get("respuesta_4","Dato no encontrado")}\n")
    else:
        retorno = False
        
    return retorno

def jugar_preguntados_consola(lista_preguntas:list,datos_juego:dict) -> bool:
    
    if type(lista_preguntas) == list and len(lista_preguntas) > 0 and type(datos_juego) == dict:
        retorno = True
        
        mezclar_lista(lista_preguntas)

        
        while datos_juego.get("cantidad_vidas",0) != 0 and datos_juego.get("tiempo_restante",0) > 0:
            pregunta_actual = obtener_pregunta_actual(datos_juego,lista_preguntas)
            mostrar_datos_juego_consola(datos_juego)
            mostrar_pregunta_consola(pregunta_actual)
            respuesta = pedir_numero_consola("Su opcion: ","ERROR (1-4)\nSu opcion: ",1,4)
            verificar_respuesta(pregunta_actual,datos_juego,respuesta)
            mostrar_resultado_consola(pregunta_actual,respuesta)
            pasar_pregunta(datos_juego,lista_preguntas)
            actualizar_tiempo(datos_juego)
        terminar_juego(datos_juego)
    else:
        retorno = False
        
    return retorno

def obtener_pregunta_actual(datos_juego:dict,lista_preguntas:list) -> dict | None:
    if type(datos_juego) == dict and type(lista_preguntas) == list and len(lista_preguntas) > 0 and datos_juego.get("indice") != None:
        indice = datos_juego.get("indice")
        pregunta = lista_preguntas[indice]
    else:
        pregunta = None
        
    return pregunta    

def modificar_vida(datos_juego:dict,incremento:int) -> bool:
    if type(datos_juego) == dict and datos_juego.get("cantidad_vidas") != None:
        retorno = True
        datos_juego["cantidad_vidas"] += incremento
    else:
        retorno = False
        
    return retorno

def modificar_puntuacion(datos_juego:dict,incremento:int) -> bool:
    if type(datos_juego) == dict and datos_juego.get("puntuacion") != None:
        retorno = True
        datos_juego["puntuacion"] += incremento
    else:
        retorno = False
        
    return retorno

def mostrar_datos_juego_consola(datos_juego:dict) -> bool:
    print(f"TIEMPO RESTANTE: {datos_juego.get("tiempo_restante","Dato erroneo")} segundos")
    print(f"VIDAS: {datos_juego.get("cantidad_vidas","Dato erroneo")}")
    print(f"PUNTACION: {datos_juego.get("puntuacion","Dato erroneo")} puntos\n")
    
def mostrar_resultado_consola(pregunta_actual:dict,respuesta:int) -> bool:
    if type(pregunta_actual) == dict and pregunta_actual.get("respuesta_correcta") != None:
        retorno = True
        os.system('cls')
        os.system('cls')
        if respuesta == pregunta_actual.get("respuesta_correcta"):
            print("RESPUESTA CORRECTA")
        else:
            print("RESPUESTA INCORRECTA")
        limpiar_consola()
    else:
        retorno = False
        
    return retorno

def verificar_respuesta(pregunta_actual:dict,datos_juego:dict,respuesta:int):
    from Juego import estado_powerups
    variable = datos_juego.get("dificultad")
    resta = 0
    suma = 0
    if variable == "facil":
        suma = 75
        resta = -15
    elif variable == "normal":
        suma = 100
        resta = -25
    elif variable == "dificil":
        suma = 150
        resta = -50
    elif variable == "personalizado":
        suma = datos_juego.get("puntos_perso")
        resta = datos_juego.get("resta_puntos_perso")
    if type(pregunta_actual) == dict and pregunta_actual.get("respuesta_correcta") != None:
        retorno = True
        if respuesta == pregunta_actual.get("respuesta_correcta"):
            if estado_powerups["x2"] == True:
                suma = suma*2
                estado_powerups["x2"] = False
            else:
                pass
            datos_juego["correctas_consecutivas"] +=1
            if datos_juego["correctas_consecutivas"] == 5:
                modificar_vida(datos_juego,1)
                datos_juego["correctas_consecutivas"] = 0
            modificar_puntuacion(datos_juego,suma)
        # elif estado_powerups["doble_chance"] == True:
        #      SONIDO_ERROR.play()
        #      retorno = "doble_chance"
        else:
            SONIDO_ERROR.play()
            datos_juego["correctas_consecutivas"] = 0
            modificar_puntuacion(datos_juego,resta)
            modificar_vida(datos_juego,-1)
    else:
        retorno = False
        
    return retorno

def pasar_pregunta(datos_juego:dict,lista_preguntas:list) -> bool:
    if type(datos_juego) == dict and datos_juego.get("indice") != None:
        retorno = True
        datos_juego["indice"] += 1
        verificar_indice(datos_juego,lista_preguntas)
    else:
        retorno = False 
        
    return retorno

def repetir_pregunta(datos_juego:dict,lista_preguntas:list) -> bool:
    if type(datos_juego) == dict and datos_juego.get("indice") != None:
        retorno = True
        verificar_indice(datos_juego,lista_preguntas)
    else:
        retorno = False 
        
    return retorno

def verificar_indice(datos_juego:dict,lista_preguntas:list) -> None:
    if datos_juego["indice"] == len(lista_preguntas):
        datos_juego["indice"] = 0
        mezclar_lista(lista_preguntas)
        
def mezclar_lista(lista_preguntas:dict) -> bool:
    if type(lista_preguntas) == list and len(lista_preguntas):
        retorno = True
        random.shuffle(lista_preguntas)
    else:
        retorno = False
    
    return retorno

def reiniciar_estadisticas(datos_juego:dict) -> bool:
    if type(datos_juego) == dict:
        retorno = True
        datos_juego.update({
            "tiempo_total":TIEMPO_TOTAL,
            "puntuacion":0,
            "cantidad_vidas":CANTIDAD_VIDAS,
        })
    else:
        retorno = False
    
    return retorno

def terminar_juego(datos_juego:dict) -> bool:
    if type(datos_juego) == dict:
        print("GAME OVER\n")
        datos_juego["nombre"] = input("Ingrese su nombre: ")
        mostrar_resultados(datos_juego)
        reiniciar_estadisticas(datos_juego)
        retorno = True
    else:
        retorno = False

    return retorno
        
def mostrar_resultados(datos_juego:dict) -> bool:
    if type(datos_juego) == dict:
        retorno = True
        print(f"PARTIDA FINALIZADA EL DIA: {datetime.datetime.now()}")
        print(f"NOMBRE: {datos_juego.get("nombre","No encontrado")}")
        print(f"PUNTUACION TOTAL: {datos_juego.get("puntuacion","No encontrado")} PUNTOS")
    else:
        retorno = False
        
    return retorno

def actualizar_tiempo(tiempo_inicio:float,tiempo_actual:float,datos_juego:dict) -> bool:
    if type(datos_juego) == dict:
        retorno = True
        while datos_juego > 0:
            tiempo_transcurrido = int(tiempo_actual - tiempo_inicio)
            datos_juego["tiempo_restante"] = TIEMPO_TOTAL - tiempo_transcurrido
    else:
        retorno = False
        
    return retorno
    
#FUNCIONES PYGAME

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

def crear_lista_respuestas(textura:str,x:int,y:int,cantidad_respuestas:int) -> list:
    lista_respuestas = []

    for i in range(cantidad_respuestas):
        cuadro_respuesta = crear_elemento_juego(textura,ANCHO_RESPUESTA,ALTO_RESPUESTA,x,y)
        lista_respuestas.append(cuadro_respuesta)
        y += 70
    
    return lista_respuestas

def mostrar_datos_juego_pygame(pantalla:pygame.Surface,datos_juego:dict):

    mostrar_texto(pantalla,f"Tiempo restante: {datos_juego.get("tiempo_restante")} s",(CENTRO_X,CENTRO_Y*0.1),FUENTE_ARIAL_20)
    mostrar_texto(pantalla,f"Puntuacion: {datos_juego.get("puntuacion")}",(CENTRO_X*0.5,CENTRO_Y*0.1),FUENTE_ARIAL_20)
    mostrar_texto(pantalla,f"Vidas: {datos_juego.get("cantidad_vidas")}",(CENTRO_X*1.5, CENTRO_Y*0.1),FUENTE_ARIAL_20)
    
def responder_pregunta_pygame(lista_respuestas:list,pos_click:tuple,sonido:pygame.mixer.Sound,datos_juego:dict,lista_preguntas:list,pregunta_actual:dict) -> bool:
    #Verificar que todo sea correcta
    auxiliar = ""
    from Juego import estado_powerups
    import random
    for i in range(len(lista_respuestas)):
        if lista_respuestas[i]["rectangulo"].collidepoint(pos_click):
                sonido.play()
                respuesta = i + 1
                verificar_respuesta(pregunta_actual,datos_juego,respuesta)
                # if auxiliar == "doble_chance":
                #     estado_powerups["doble_chance"] = False
                #     repetir_pregunta(datos_juego,lista_preguntas)
                # else:
                pasar_pregunta(datos_juego,lista_preguntas)
def mostrar_pregunta_pygame(pregunta_actual:dict,pantalla:pygame.Surface,cuadro_pregunta:dict,lista_respuestas:list) -> bool:
    from Juego import estado_powerups
    if type(pregunta_actual) == dict:
        retorno = True
        mostrar_texto(cuadro_pregunta["superficie"],pregunta_actual.get("descripcion"),(20,60),FUENTE_ARIAL_30)
        pantalla.blit(cuadro_pregunta["superficie"],cuadro_pregunta["rectangulo"])
        mostrar_texto(lista_respuestas[0]["superficie"],pregunta_actual.get("respuesta_1"),(20,20),FUENTE_ARIAL_20,COLOR_BLANCO)
        mostrar_texto(lista_respuestas[1]["superficie"],pregunta_actual.get("respuesta_2"),(20,20),FUENTE_ARIAL_20,COLOR_BLANCO)
        mostrar_texto(lista_respuestas[2]["superficie"],pregunta_actual.get("respuesta_3"),(20,20),FUENTE_ARIAL_20,COLOR_BLANCO)
        mostrar_texto(lista_respuestas[3]["superficie"],pregunta_actual.get("respuesta_4"),(20,20),FUENTE_ARIAL_20,COLOR_BLANCO)      
        for i in range(len(lista_respuestas)):
            pantalla.blit(lista_respuestas[i]["superficie"],lista_respuestas[i]["rectangulo"]) 
    else:
        retorno = False
        
    return retorno

def crear_lista_botones(textura:str,x:int,y:int,cantidad_botones:int) -> list:
    lista_botones = []

    for i in range(cantidad_botones):
        boton = crear_elemento_juego(textura,ANCHO_BOTON,ALTO_BOTON,x,y)
        lista_botones.append(boton)
        y += 85
    
    return lista_botones

def cambiar_musica_fondo(musica:str,datos_juego:dict) -> bool:
    if os.path.exists(musica):
        retorno = True
        pygame.mixer.init()
        pygame.mixer.music.stop()
        pygame.mixer.music.load(musica)
        volumen = datos_juego.get("volumen_musica",0)            
        pygame.mixer.music.set_volume(volumen / 100)#Espera un float entre 0 y 1
        pygame.mixer.music.play(-1)
    else:
        retorno = False
        
    return retorno

def guardar_partida(datos_juego:dict):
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

def obtener_ranking():
    archivo = "partidas.json"

    if not os.path.exists(archivo):
        return []

    with open(archivo, "r", encoding="utf-8") as f:
        datos = json.load(f)

    partidas = datos["partidas"]

    partidas_ordenadas = sorted(partidas, key=lambda x: x["puntaje"], reverse=True)

    return partidas_ordenadas[:10]