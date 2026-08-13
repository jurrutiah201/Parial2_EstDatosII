import time


def obtener_valor(producto, criterio):
    if criterio == "precio":
        return producto.precio
    else:
        return producto.calificacionPromedio


def debe_ir_antes(producto1, producto2, criterio):
    if criterio == "precio":
        return producto1.precio < producto2.precio
    else:
        return producto1.calificacionPromedio > producto2.calificacionPromedio


# ****************************************
# *          INSERTION SORT              *
# ****************************************

def insertion_sort(productos, criterio):

    lista = productos.copy()

    inicio = time.perf_counter()

    for i in range(1, len(lista)):

        actual = lista[i]
        j = i - 1

        while j >= 0 and debe_ir_antes(
            actual,
            lista[j],
            criterio
        ):

            lista[j + 1] = lista[j]
            j -= 1

        lista[j + 1] = actual

    fin = time.perf_counter()

    tiempo = fin - inicio

    return lista, tiempo


# ****************************************
# *            MERGE SORT                *
# ****************************************

def merge_sort(productos, criterio):

    lista = productos.copy()

    inicio = time.perf_counter()

    resultado = merge_sort_interno(
        lista,
        criterio
    )

    fin = time.perf_counter()

    tiempo = fin - inicio

    return resultado, tiempo


def merge_sort_interno(lista, criterio):

    if len(lista) <= 1:
        return lista

    mitad = len(lista) // 2

    izquierda = merge_sort_interno(
        lista[:mitad],
        criterio
    )

    derecha = merge_sort_interno(
        lista[mitad:],
        criterio
    )

    return combinar(
        izquierda,
        derecha,
        criterio
    )


def combinar(izquierda, derecha, criterio):

    resultado = []

    i = 0
    j = 0

    while i < len(izquierda) and j < len(derecha):

        if debe_ir_antes(
            izquierda[i],
            derecha[j],
            criterio
        ):

            resultado.append(izquierda[i])
            i += 1

        else:

            resultado.append(derecha[j])
            j += 1

    resultado.extend(izquierda[i:])
    resultado.extend(derecha[j:])

    return resultado


# ****************************************
# *            QUICK SORT                *
# ****************************************

def quick_sort(productos, criterio):

    lista = productos.copy()

    inicio = time.perf_counter()

    resultado = quick_sort_interno(
        lista,
        criterio
    )

    fin = time.perf_counter()

    tiempo = fin - inicio

    return resultado, tiempo


def quick_sort_interno(lista, criterio):

    if len(lista) <= 1:
        return lista

    pivote = lista[len(lista) // 2]

    menores = []
    iguales = []
    mayores = []

    for producto in lista:

        valor_producto = obtener_valor(
            producto,
            criterio
        )

        valor_pivote = obtener_valor(
            pivote,
            criterio
        )

        if criterio == "precio":

            if valor_producto < valor_pivote:
                menores.append(producto)

            elif valor_producto > valor_pivote:
                mayores.append(producto)

            else:
                iguales.append(producto)

        else:

            if valor_producto > valor_pivote:
                menores.append(producto)

            elif valor_producto < valor_pivote:
                mayores.append(producto)

            else:
                iguales.append(producto)

    return (
        quick_sort_interno(menores, criterio)
        + iguales
        + quick_sort_interno(mayores, criterio)
    )