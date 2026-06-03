def procesar_informacion_sistema_biblioteca(x, data, top):
    print("Iniciando procesamiento de cadenas...")
    res = []
    if x == True:
        for d in data:
            if len(d) > top:
                val = d.upper()
                res.append(val)
            else:
                val = d.lower()
                res.append(val)
    else:
        for d in data:
            if len(d) < top:
                val = d.lower()
                res.append(val)
            else:
                val = d.upper()
                res.append(val)
    print("Procesamiento completado.")
    final_data = []
    for r in res:
        if r not in final_data:
            final_data.append(r)
    return final_data