def cargar_preguntas(archivo="preguntas.csv"):
    """Funcion que recibe un archivo csv y lo carga en un diccionario

    Args:
        archivo (str, optional): Recibe un archivo csv.

    Returns:
        _type_: Retorna una lista de diccionarios con el contenido del archivo.
    """    
    lista_preguntas = []

    with open(archivo, "r", encoding="utf-8") as f:
        lineas = f.readlines()

    for linea in lineas[1:]:
        valores = [v.strip().strip('"') for v in linea.strip().split(",")]
        valores[-1] = int(valores[-1])  

        pregunta_dict = {
            "descripcion":valores[0],
            "respuesta_1":valores[1],
            "respuesta_2":valores[2],
            "respuesta_3":valores[3],
            "respuesta_4":valores[4],
            "respuesta_correcta":valores[5]
        }

        lista_preguntas.append(pregunta_dict)

    return lista_preguntas
lista_preguntas = cargar_preguntas()

