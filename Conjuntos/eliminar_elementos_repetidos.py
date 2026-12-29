# archivo exclusiovo de conjuntos donde solo hay una funcion que se usa mucho y que elimina repetidos


# dict.fromkeys(elementos) imagina que tenemos uan lista [1,1,2,3] y queremos eliminar los repetidos, dict.fromkeys tarnsforma en un diccionario la lista asi :

# None: {3: None, 1: None, 2: None} es decir te quita los repetidos, si lo pasas a lista solo te quedas los keys es decir [1,2,3]

# si queires que guarde la list tanto keys, values solo guardar list(dict.items)

def eliminar_repetidos(elementos):

    return list(dict.fromkeys(elementos))