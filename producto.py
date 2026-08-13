import random


class Producto:
    def __init__(self, id, nombre, precio, categoria, stock, calificacionPromedio):
        self.id = id
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria
        self.stock = stock
        self.calificacionPromedio = calificacionPromedio

    def __str__(self):
        return (
            f"ID: {self.id} | "
            f"Libro: {self.nombre} | "
            f"Precio: ${self.precio:.2f} | "
            f"Categoria: {self.categoria} | "
            f"Stock: {self.stock} | "
            f"Calificacion: {self.calificacionPromedio:.1f}"
        )


def generar_productos():

    titulos = [
        "Cien anos de soledad",
        "Don Quijote de la Mancha",
        "El principito",
        "1984",
        "Orgullo y prejuicio",
        "Crimen y castigo",
        "El viejo y el mar",
        "La metamorfosis",
        "Rayuela",
        "Pedro Paramo",
        "La Odisea",
        "La Iliada",
        "Hamlet",
        "Romeo y Julieta",
        "El retrato de Dorian Gray",
        "Moby Dick",
        "Dracula",
        "Frankenstein",
        "Los miserables",
        "El conde de Montecristo",
        "La divina comedia",
        "El arte de la guerra",
        "El nombre de la rosa",
        "Fahrenheit 451",
        "Un mundo feliz",
        "Rebelion en la granja",
        "El extranjero",
        "La peste",
        "El proceso",
        "El alquimista",
        "Siddhartha",
        "Demian",
        "La tregua",
        "El tunel",
        "Como agua para chocolate",
        "La casa de los espiritus",
        "El amor en los tiempos del colera",
        "Cronica de una muerte anunciada",
        "Ensayo sobre la ceguera",
        "El perfume",
        "Los tres mosqueteros",
        "Viaje al centro de la Tierra",
        "Veinte mil leguas de viaje submarino",
        "La vuelta al mundo en 80 dias",
        "Robinson Crusoe",
        "Las aventuras de Tom Sawyer",
        "Alicia en el pais de las maravillas",
        "El Hobbit",
        "Fundacion",
        "Yo Robot"
    ]

    categorias = [
        "Novela",
        "Literatura clasica",
        "Ciencia ficcion",
        "Fantasía",
        "Aventura",
        "Drama",
        "Historia",
        "Filosofia"
    ]

    productos = []

    for i in range(50):

        id_producto = 1001 + i

        precio = round(
            random.uniform(2.50, 25.00),
            2
        )

        categoria = random.choice(categorias)

        stock = random.randint(1, 8)

        calificacion = round(
            random.uniform(1.0, 5.0),
            1
        )

        libro = Producto(
            id_producto,
            titulos[i],
            precio,
            categoria,
            stock,
            calificacion
        )

        productos.append(libro)

    return productos