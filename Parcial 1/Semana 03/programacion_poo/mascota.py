# ============================================================
# Módulo mascota.py - Programación Orientada a Objetos
# ------------------------------------------------------------
# Aquí se define la clase Mascota. Una clase es un "molde"
# que agrupa los datos (atributos) y los comportamientos
# (métodos) de una mascota.
# ============================================================


class Mascota:
    """Representa una mascota con nombre, especie, edad y sus características.

    Abstracción: de una mascota real solo se toman los datos y
    acciones que le importan al sistema (nombre, especie, edad,
    sexo, raza, color, ojos, mostrar su información y hacer su sonido).
    """

    # Sonidos conocidos según la especie (en minúsculas)
    SONIDOS = {
        "perro": "¡Guau guau!",
        "gato": "¡Miau!",
        "pájaro": "¡Pío pío!",
        "pajaro": "¡Pío pío!",
        "loro": "¡Hola, hola!",
        "vaca": "¡Muuu!",
        "pato": "¡Cuac cuac!",
        "hámster": "¡Squeak!",
        "hamster": "¡Squeak!",
    }

    def __init__(self, nombre, especie, edad, sexo, raza, color, ojos):
        """Constructor: se ejecuta al crear un objeto y asigna sus atributos."""
        # Atributos básicos
        self.nombre = nombre      # Atributo: nombre de la mascota
        self.especie = especie    # Atributo: especie (perro, gato, etc.)
        self.edad = edad          # Atributo: edad en años
        self.sexo = sexo          # Atributo: macho o hembra
        # Características físicas
        self.raza = raza          # Atributo: raza (por ejemplo, Pinscher)
        self.color = color        # Atributo: color del pelaje
        self.ojos = ojos          # Atributo: color de ojos

    def mostrar_informacion(self):
        """Método que muestra de forma organizada los atributos del objeto."""
        print("=== INFORMACIÓN DE LA MASCOTA ===")
        print(f"Nombre  : {self.nombre}")
        print(f"Especie : {self.especie}")
        print(f"Edad    : {self.edad} año(s)")
        print(f"Sexo    : {self.sexo}")
        print(f"Raza    : {self.raza}")
        print(f"Color   : {self.color}")
        print(f"Ojos    : {self.ojos}")

    def hacer_sonido(self):
        """Método que muestra el sonido característico según la especie."""
        sonido = self.SONIDOS.get(self.especie.lower(), "...(sonido desconocido)")
        print(f"{self.nombre} dice: {sonido}")
