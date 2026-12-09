# Semana 3 · Gestión de mascotas en Python

**Estudiante:** JOSE AGUSTIN AYALA SUATUNCE

**Asignatura:** Programación Orientada a Objetos

**Tema:** Comparación entre programación tradicional y programación orientada a objetos

El objetivo es registrar el nombre, la especie y la edad de una mascota y mostrar su ficha. Los dos programas resuelven esta tarea con formas distintas de organizar los datos.

## Cómo ejecutar los programas

Se necesita Python 3. No hace falta instalar bibliotecas adicionales. Abre una terminal en la carpeta principal del proyecto y ejecuta cada programa por separado.

### 1. Programación tradicional

```bash
python programacion_tradicional/tradicional.py
```

En [tradicional.py](programacion_tradicional/tradicional.py), la función `registrar_mascota()` solicita los tres datos por teclado. La función `mostrar_informacion()` los recibe como argumentos e imprime la ficha. Si un campo queda vacío o la edad es incorrecta, el programa vuelve a pedir ese dato.

Para probarlo, escribe `Luna`, `Perro` y `3`, presionando Enter después de cada respuesta. La edad se registra en años cumplidos. Para una mascota menor de un año, escribe `0`.

### 2. Programación orientada a objetos

```bash
python programacion_poo/main.py
```

En [mascota.py](programacion_poo/mascota.py) se define la clase `Mascota` con los atributos `nombre`, `especie` y `edad`. En [main.py](programacion_poo/main.py) se crean dos objetos con datos de ejemplo. Cada uno ejecuta los métodos `mostrar_informacion()` y `hacer_sonido()`.

| Nombre | Especie | Edad | Sonido |
| --- | --- | --- | --- |
| Luna | Perro | 3 años | ¡Guau! |
| Milo | Gato | 1 año | ¡Miau! |

## Reflexión personal

Al comparar la ficha de Luna en los dos programas, vi que el resultado era el mismo. La diferencia se hizo más clara al revisar cómo se imprime la edad. En la versión tradicional pasé el nombre, la especie y la edad a la función. En la versión orientada a objetos, cada mascota consulta su propia edad mediante `self.edad` al ejecutar `mostrar_informacion()`.

Para mostrar una sola ficha me resultó más sencillo trabajar con funciones. Al incluir a Milo, entendí la utilidad de definir una clase una sola vez. Los dos animales comparten los métodos, pero cada uno conserva sus datos. Si quisiera agregar el sonido de un loro, cambiaría `hacer_sonido()` en la clase y podría mantener el mismo recorrido en `main.py`. Para este ejercicio bastó con representar tres características de cada animal. Esa selección de los datos necesarios me ayudó a entender la abstracción.
