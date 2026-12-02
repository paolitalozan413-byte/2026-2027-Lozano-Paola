# Tarea Semana 2 - Programación Orientada a Objetos
# Estudiante: Paola Lozano
# Tema: Clases y objetos en Python
# Objeto del mundo real: Celular


class Celular:
    """Representa un celular con sus características y acciones básicas."""

    def __init__(self, marca, modelo, almacenamiento_gb, bateria):
        # Atributos del celular
        self.marca = marca
        self.modelo = modelo
        self.almacenamiento_gb = almacenamiento_gb
        self.bateria = bateria          # porcentaje de batería (0 a 100)
        self.encendido = False          # el celular empieza apagado

    def encender(self):
        """Enciende el celular si tiene batería."""
        if self.bateria > 0:
            self.encendido = True
            print(f"El {self.marca} {self.modelo} se ha encendido.")
        else:
            print(f"El {self.marca} {self.modelo} no tiene batería. Debe cargarlo.")

    def apagar(self):
        """Apaga el celular."""
        self.encendido = False
        print(f"El {self.marca} {self.modelo} se ha apagado.")

    def hacer_llamada(self, numero):
        """Realiza una llamada si el celular está encendido y gasta 10% de batería."""
        if not self.encendido:
            print("No se puede llamar: el celular está apagado.")
        elif self.bateria < 10:
            print("No se puede llamar: batería insuficiente.")
        else:
            self.bateria -= 10
            print(f"Llamando al {numero} desde el {self.marca} {self.modelo}...")
            print(f"Batería restante: {self.bateria}%")

    def cargar_bateria(self, porcentaje):
        """Carga la batería sin pasar del 100%."""
        self.bateria = min(self.bateria + porcentaje, 100)
        print(f"El {self.marca} {self.modelo} se cargó. Batería actual: {self.bateria}%")

    def mostrar_informacion(self):
        """Muestra los datos del celular."""
        estado = "Encendido" if self.encendido else "Apagado"
        print("----- Información del celular -----")
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Almacenamiento: {self.almacenamiento_gb} GB")
        print(f"Batería: {self.bateria}%")
        print(f"Estado: {estado}")
        print("-----------------------------------")


# Programa principal: creación y uso de objetos
if __name__ == "__main__":
    # Objeto 1
    celular1 = Celular("Samsung", "Galaxy A55", 128, 80)
    # Objeto 2
    celular2 = Celular("Apple", "iPhone 15", 256, 5)

    print("=== CELULAR 1 ===")
    celular1.mostrar_informacion()
    celular1.encender()
    celular1.hacer_llamada("0991234567")
    celular1.apagar()
    celular1.mostrar_informacion()

    print()
    print("=== CELULAR 2 ===")
    celular2.mostrar_informacion()
    celular2.encender()
    celular2.hacer_llamada("0987654321")   # no alcanza la batería
    celular2.cargar_bateria(50)
    celular2.hacer_llamada("0987654321")
    celular2.mostrar_informacion()
