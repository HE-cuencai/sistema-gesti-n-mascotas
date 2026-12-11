class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        print("Información de la mascota:")
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad:", self.edad, "años")

    def hacer_sonido(self):
        if self.especie == "perro":
            return "Guau!"
        elif self.especie == "gato":
            return "Miau!"
        else:
            print(" hace un sonido desconocido.")

    