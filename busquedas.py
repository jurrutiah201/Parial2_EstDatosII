import time


# ****************************************
# *         BUSQUEDA BINARIA             *
# ****************************************

def busqueda_binaria(productos, id_buscado):

    izquierda = 0
    derecha = len(productos) - 1

    inicio = time.perf_counter()

    while izquierda <= derecha:

        medio = (izquierda + derecha) // 2

        if productos[medio].id == id_buscado:

            fin = time.perf_counter()
            tiempo = fin - inicio

            return productos[medio], tiempo

        elif productos[medio].id < id_buscado:

            izquierda = medio + 1

        else:

            derecha = medio - 1

    fin = time.perf_counter()
    tiempo = fin - inicio

    return None, tiempo


# ****************************************
# *          BUSQUEDA LINEAL             *
# ****************************************

def busqueda_por_nombre(productos, texto):

    resultados = []

    inicio = time.perf_counter()

    texto = texto.lower()

    for producto in productos:

        if texto in producto.nombre.lower():
            resultados.append(producto)

    fin = time.perf_counter()
    tiempo = fin - inicio

    return resultados, tiempo


# ****************************************
# *       ORDENAR PRODUCTOS POR ID       *
# ****************************************

def ordenar_por_id(productos):

    lista = productos.copy()

    for i in range(1, len(lista)):

        actual = lista[i]
        j = i - 1

        while j >= 0 and lista[j].id > actual.id:

            lista[j + 1] = lista[j]
            j -= 1

        lista[j + 1] = actual

    return lista