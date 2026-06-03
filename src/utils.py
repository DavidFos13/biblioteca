def transformar_texto(cadena, pasar_a_mayuscula):
    return cadena.upper() if pasar_a_mayuscula else cadena.lower()

def formatear_lista_textos(aplicar_filtro, lista_cadenas, longitud_limite):

    if not aplicar_filtro:
        return list(set(lista_cadenas))

    resultados = []
    for cadena in lista_cadenas:
        debe_ser_mayuscula = len(cadena) > longitud_limite
        resultados.append(transformar_texto(cadena, debe_ser_mayuscula))

    return list(set(resultados))
