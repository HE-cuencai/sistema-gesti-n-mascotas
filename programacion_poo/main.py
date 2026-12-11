from mascota import Mascota

def registrar_mascota():
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = int(input("Ingrese la edad de la mascota: "))

    return Mascota(nombre, especie, edad)

def main():

    print("Registro de la primera mascota")
    mascota1 = registrar_mascota()

    print("\nRegistro de la segunda mascota")
    mascota2 = registrar_mascota()

    print("\nInformación de la primera mascota:")
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    print("\nInformación de la segunda mascota:")
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()

if __name__ == "__main__":
        main()
