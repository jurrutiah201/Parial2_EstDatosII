from producto import generar_productos
from ordenamientos import insertion_sort, merge_sort, quick_sort
from busquedas import (
    ordenar_por_id,
    busqueda_binaria,
    busqueda_por_nombre
)


def mostrar_productos(productos):
    print("\n****************************************")
    print("*        CATALOGO DE LIBROS USADOS     *")
    print("****************************************")

    for producto in productos:
        print(producto)


def mostrar_resultado_ordenamiento(nombre, productos, tiempo):

    print("\n****************************************")
    print(f"*       {nombre.upper():^28} *")
    print("****************************************")

    for producto in productos:
        print(producto)

    print(f"\nTiempo de ejecucion: {tiempo:.10f} segundos")


def menu_ordenamiento(productos):

    print("\n****************************************")
    print("*       CRITERIO DE ORDENAMIENTO       *")
    print("****************************************")
    print("1. Precio ascendente")
    print("2. Calificacion descendente")

    opcion = input("\nSeleccione una opcion: ")

    if opcion == "1":
        criterio = "precio"

    elif opcion == "2":
        criterio = "calificacion"

    else:
        print("\nOpcion no valida.")
        return

    print("\n****************************************")
    print("*       METODO DE ORDENAMIENTO         *")
    print("****************************************")
    print("1. Insertion Sort")
    print("2. Merge Sort")
    print("3. Quick Sort")
    print("4. Comparar los tres metodos")

    metodo = input("\nSeleccione una opcion: ")

    if metodo == "1":

        ordenados, tiempo = insertion_sort(
            productos,
            criterio
        )

        mostrar_resultado_ordenamiento(
            "Insertion Sort",
            ordenados,
            tiempo
        )

    elif metodo == "2":

        ordenados, tiempo = merge_sort(
            productos,
            criterio
        )

        mostrar_resultado_ordenamiento(
            "Merge Sort",
            ordenados,
            tiempo
        )

    elif metodo == "3":

        ordenados, tiempo = quick_sort(
            productos,
            criterio
        )

        mostrar_resultado_ordenamiento(
            "Quick Sort",
            ordenados,
            tiempo
        )

    elif metodo == "4":

        insercion, tiempo_insercion = insertion_sort(
            productos,
            criterio
        )

        mezcla, tiempo_merge = merge_sort(
            productos,
            criterio
        )

        rapido, tiempo_quick = quick_sort(
            productos,
            criterio
        )

        print("\n****************************************")
        print("*      COMPARACION DE RESULTADOS       *")
        print("****************************************")

        print(
            f"Insertion Sort : "
            f"{tiempo_insercion:.10f} segundos"
        )

        print(
            f"Merge Sort     : "
            f"{tiempo_merge:.10f} segundos"
        )

        print(
            f"Quick Sort     : "
            f"{tiempo_quick:.10f} segundos"
        )

    else:

        print("\nOpcion no valida.")


def menu_busqueda_id(productos):

    productos_ordenados = ordenar_por_id(productos)

    try:

        id_buscado = int(
            input("\nIngrese el ID del libro: ")
        )

    except ValueError:

        print("\nEl ID debe ser numerico.")
        return

    producto, tiempo = busqueda_binaria(
        productos_ordenados,
        id_buscado
    )

    if producto is not None:

        print("\n****************************************")
        print("*          LIBRO ENCONTRADO            *")
        print("****************************************")

        print(producto)

    else:

        print("\nNo se encontro un libro con ese ID.")

    print(
        f"\nTiempo de busqueda: "
        f"{tiempo:.10f} segundos"
    )


def menu_busqueda_nombre(productos):

    texto = input(
        "\nIngrese parte del nombre del libro: "
    )

    resultados, tiempo = busqueda_por_nombre(
        productos,
        texto
    )

    if resultados:

        print("\n****************************************")
        print("*       RESULTADOS ENCONTRADOS         *")
        print("****************************************")

        for producto in resultados:
            print(producto)

    else:

        print("\nNo se encontraron coincidencias.")

    print(
        f"\nTiempo de busqueda: "
        f"{tiempo:.10f} segundos"
    )


def main():

    productos = generar_productos()

    opcion = ""

    while opcion != "5":

        print("\n****************************************")
        print("*     TIENDA ONLINE DE LIBROS USADOS   *")
        print("****************************************")
        print("1. Mostrar catalogo")
        print("2. Ordenar productos")
        print("3. Buscar producto por ID")
        print("4. Buscar producto por nombre")
        print("5. Salir")

        opcion = input("\nSeleccione una opcion: ")

        if opcion == "1":

            mostrar_productos(productos)

        elif opcion == "2":

            menu_ordenamiento(productos)

        elif opcion == "3":

            menu_busqueda_id(productos)

        elif opcion == "4":

            menu_busqueda_nombre(productos)

        elif opcion == "5":

            print("\n****************************************")
            print("*          PROGRAMA FINALIZADO         *")
            print("****************************************")

        else:

            print("\nOpcion no valida.")


if __name__ == "__main__":
    main()