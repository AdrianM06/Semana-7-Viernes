class Cliente:
    def __init__(self, nombre, cedula, edad):
        self.nombre = nombre
        self.cedula = cedula
        self.edad = edad

    def __str__(self):
        return f"Cliente: {self.nombre} -- Cedula: {self.cedula} -- Edad: {self.edad}"

