# Tarea semana 3 – Programación Tradicional vs. Programación Orientada a Objetos

**Asignatura:** Programación Orientada a Objetos
**Estudiante:** Paola Lozano
**Lenguaje:** Python 3

---

## Objetivo
Comparar dos formas de resolver el mismo problema, **registrar y mostrar la información de una mascota** (nombre, especie y edad, más sus características: sexo, raza, color y color de ojos), usando:
1. **Programación Tradicional** (variables y funciones).
2. **Programación Orientada a Objetos** (clases, objetos, atributos y métodos).

## Estructura

```
Semana 03/
├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
└── README.md
```

## Programa 1: Programación Tradicional
Archivo: `programacion_tradicional/tradicional.py`

- No usa clases ni objetos.
- `registrar_mascota()`: pide por teclado el nombre, la especie, la edad (valida que sea un número), el sexo, la raza, el color y el color de ojos, y devuelve los datos.
- `mostrar_mascota(nombre, especie, edad, sexo, raza, color, ojos)`: recibe los datos como parámetros y los muestra de forma organizada.
- `main()`: guarda los datos en variables y se los pasa a la función que los muestra.

## Programa 2: Programación Orientada a Objetos
Archivos: `programacion_poo/mascota.py` y `programacion_poo/main.py`

- **`mascota.py`** define la clase `Mascota`:
  - **Atributos:** `nombre`, `especie`, `edad` y las características `sexo`, `raza`, `color` y `ojos` (se asignan en el constructor `__init__`).
  - **Métodos:**
    - `mostrar_informacion()`: muestra los datos de la mascota.
    - `hacer_sonido()`: muestra el sonido según la especie (Perro → "¡Guau guau!", Gato → "¡Miau!").
- **`main.py`** importa la clase, crea **tres objetos** y ejecuta sus métodos:
  - `mascota1`: **Polaca**, perro macho, raza Pinscher, rubio y de ojos azules.
  - `mascota2`: **Michi**, gata siamés, color crema y ojos celestes.
  - `mascota3`: **Kiwi**, loro macho, raza Amazona, verde y de ojos negros.

### Conceptos aplicados
- **Clase:** el molde `Mascota`.
- **Objeto:** cada mascota creada (`mascota1`, `mascota2`, `mascota3`).
- **Atributos:** las características de cada objeto (`nombre`, `especie`, `edad`, `sexo`, `raza`, `color`, `ojos`).
- **Métodos:** las acciones del objeto (`mostrar_informacion()`, `hacer_sonido()`).
- **Abstracción:** de una mascota real solo se toman los datos y acciones que necesita el sistema.

## Cómo ejecutar

```bash
# Programa tradicional
cd "Parcial 1/Semana 03/programacion_tradicional"
python tradicional.py

# Programa POO
cd "Parcial 1/Semana 03/programacion_poo"
python main.py
```

## Reflexión: diferencias encontradas

| Aspecto | Programación Tradicional | Programación Orientada a Objetos |
|---|---|---|
| Organización | Variables y funciones separadas | Datos y funciones juntos dentro de una clase |
| Datos | Se guardan en variables sueltas y se pasan de función en función | Cada objeto guarda sus propios datos en sus atributos |
| Varias mascotas | Habría que crear más variables y repetir llamadas | Basta con crear otro objeto de la clase `Mascota` |
| Archivos | Todo en un solo archivo | Separado: la clase en `mascota.py` y el uso en `main.py` |
| Crecimiento | Agregar un dato obliga a cambiar todas las funciones | Se agrega un atributo o un método a la clase |

En el programa tradicional la solución es directa y sencilla para una sola mascota, pero los datos y las funciones están separados: cada función necesita recibir todos los datos como parámetros. En cambio, con POO la mascota "sabe" mostrarse y hacer su sonido por sí misma, porque sus datos y sus acciones están juntos en la clase. Esto hace que el código sea más ordenado, fácil de reutilizar (crear muchas mascotas con una sola línea cada una) y más sencillo de ampliar cuando el sistema crece. Por eso, para problemas pequeños la programación tradicional es suficiente, pero para sistemas que van a crecer la POO resulta más conveniente.
