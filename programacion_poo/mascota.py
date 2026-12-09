"""Modelo de una mascota con los datos necesarios para su ficha."""


class Mascota:
    def __init__(self, nombre, especie, edad):
        # Cada mascota conserva sus propios datos.
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        unidad = "año" if self.edad == 1 else "años"
        print("\nFicha de la mascota")
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad: {self.edad} {unidad}")

    def hacer_sonido(self):
        # Se compara la especie sin cambiar cómo aparece en la ficha.
        especie = self.especie.strip().lower()
        if especie in ("perro", "perra"):
            sonido = "¡Guau!"
        elif especie in ("gato", "gata"):
            sonido = "¡Miau!"
        else:
            sonido = "Sonido sin registrar para esta especie."

        print(f"Sonido de {self.nombre}: {sonido}")
