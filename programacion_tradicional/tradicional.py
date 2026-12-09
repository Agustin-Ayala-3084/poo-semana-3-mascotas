"""Registro de una mascota mediante variables y funciones."""


def leer_texto(mensaje):
    # Un nombre o una especie no pueden quedar en blanco.
    dato = input(mensaje).strip()
    while not dato:
        print("Escribe un dato antes de continuar.")
        dato = input(mensaje).strip()
    return dato


def registrar_mascota():
    nombre = leer_texto("Nombre de la mascota: ")
    especie = leer_texto("Especie: ")

    # Si la edad no es válida, se conservan el nombre y la especie.
    while True:
        try:
            edad = int(input("Edad en años cumplidos: "))
        except ValueError:
            print("Escribe la edad en números enteros.")
            continue

        if edad >= 0:
            break
        print("La edad no puede ser negativa.")

    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    unidad = "año" if edad == 1 else "años"
    print("\nFicha de la mascota")
    print(f"Nombre: {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad: {edad} {unidad}")


if __name__ == "__main__":
    # Los datos pasan de una función a otra como argumentos.
    nombre, especie, edad = registrar_mascota()
    mostrar_informacion(nombre, especie, edad)
