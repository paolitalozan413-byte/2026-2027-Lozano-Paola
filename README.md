# 2026-2027-Lozano-Paola

Repositorio de tareas de la asignatura **Programación Orientada a Objetos (POO)**.

**Estudiante:** Paola Lozano
**Lenguaje:** Python 3

---

## Estructura del repositorio

```
2026-2027-Lozano-Paola/
├── Parcial 1/
│   └── Tarea semana 2.py
└── README.md
```

---

## Parcial 1 – Tarea Semana 2: Clases y objetos

### Objetivo
Aplicar los conceptos básicos de **clases y objetos** representando un objeto del mundo real mediante una clase en Python.

### Objeto elegido: Celular
Se creó la clase `Celular`, que representa un teléfono celular con sus características y las acciones que puede realizar.

### Atributos
| Atributo | Descripción |
|---|---|
| `marca` | Marca del celular (por ejemplo, Samsung) |
| `modelo` | Modelo del celular (por ejemplo, Galaxy A55) |
| `almacenamiento_gb` | Capacidad de almacenamiento en GB |
| `bateria` | Porcentaje de batería (0 a 100) |
| `encendido` | Indica si el celular está encendido o apagado |

### Métodos
| Método | Qué hace |
|---|---|
| `encender()` | Enciende el celular si tiene batería |
| `apagar()` | Apaga el celular |
| `hacer_llamada(numero)` | Realiza una llamada si está encendido y gasta 10 % de batería |
| `cargar_bateria(porcentaje)` | Carga la batería sin pasar del 100 % |
| `mostrar_informacion()` | Muestra todos los datos del celular |

### Objetos creados
- `celular1`: **Samsung Galaxy A55**, 128 GB, 80 % de batería.
- `celular2`: **Apple iPhone 15**, 256 GB, 5 % de batería.

Con el `celular2` se demuestra que los métodos validan el estado del objeto: primero la llamada falla por batería insuficiente, luego se carga la batería y la llamada se realiza correctamente.

### Cómo ejecutar
1. Tener instalado Python 3.
2. Abrir una terminal en la carpeta del repositorio.
3. Ejecutar:

```bash
python "Parcial 1/Tarea semana 2.py"
```

También se puede abrir el archivo en Visual Studio Code y presionar el botón ▶ (Run).

### Ejemplo de salida
```
=== CELULAR 1 ===
----- Información del celular -----
Marca: Samsung
Modelo: Galaxy A55
Almacenamiento: 128 GB
Batería: 80%
Estado: Apagado
-----------------------------------
El Samsung Galaxy A55 se ha encendido.
Llamando al 0991234567 desde el Samsung Galaxy A55...
Batería restante: 70%
```

### Conceptos aplicados
- **Clase:** plantilla que define cómo es un celular (`class Celular`).
- **Atributos:** características de cada celular (`marca`, `modelo`, etc.).
- **Métodos:** acciones que puede realizar el celular (`encender()`, `hacer_llamada()`, etc.).
- **Objetos:** celulares concretos creados a partir de la clase (`celular1` y `celular2`).
- **Abstracción:** se representan solo las características y acciones importantes de un celular real.
