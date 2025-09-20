
class Lista_jedis:

    def __init__(self, nombre, maestros, colores, especie):
        self.nombre = nombre
        self.maestros = maestros
        self.colores = colores
        self.especie = especie

    def __str__(self):
        return f"{self.nombre} - {self.especie}"