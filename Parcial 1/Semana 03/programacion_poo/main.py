# ============================================================
# Sistema de gestión de mascotas - Programación Orientada a Objetos
# ------------------------------------------------------------
# Archivo principal: importa la clase Mascota desde mascota.py,
# crea objetos (instancias) y ejecuta sus métodos.
# ============================================================

from mascota import Mascota


def main():
    # Creación de objetos: cada uno es una instancia de la clase Mascota
    # con sus propios valores en los atributos.
    # Orden de los datos: nombre, especie, edad, sexo, raza, color, ojos
    mascota1 = Mascota("Polaca", "Perro", 3, "Macho", "Pinscher", "Rubio", "Azules")
    mascota2 = Mascota("Michi", "Gato", 2, "Hembra", "Siamés", "Crema", "Celestes")
    mascota3 = Mascota("Kiwi", "Loro", 1, "Macho", "Amazona", "Verde", "Negros")

    # Se agrupan los objetos en una lista para recorrerlos
    mascotas = [mascota1, mascota2, mascota3]

    # Cada objeto ejecuta sus propios métodos
    for numero, mascota in enumerate(mascotas, start=1):
        print(f"\n--- Mascota #{numero} ---")
        mascota.mostrar_informacion()   # Método 1: mostrar sus datos
        mascota.hacer_sonido()          # Método 2: hacer su sonido


# Punto de inicio del programa
if __name__ == "__main__":
    main()
