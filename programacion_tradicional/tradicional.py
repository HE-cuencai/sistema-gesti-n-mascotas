def registrar_mascota():
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = int(input("Ingrese la edad de la mascota: "))

    
    return nombre, especie, edad

def mostrar_informacion_mascota(nombre, especie, edad):
    print("Información de la mascota:")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad:", edad)

def main():
    nombre, especie, edad = registrar_mascota()
    mostrar_informacion_mascota(nombre, especie, edad)  

if __name__ == "__main__":
    main()  