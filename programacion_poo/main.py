"""Registro de dos mascotas y presentación de sus fichas."""

from mascota import Mascota


def main():
    # Los dos objetos se crean con la misma clase y tienen datos diferentes.
    luna = Mascota("Luna", "Perro", 3)
    milo = Mascota("Milo", "Gato", 1)

    # Cada método utiliza los atributos de la mascota que lo llama.
    for mascota in (luna, milo):
        mascota.mostrar_informacion()
        mascota.hacer_sonido()


if __name__ == "__main__":
    main()
