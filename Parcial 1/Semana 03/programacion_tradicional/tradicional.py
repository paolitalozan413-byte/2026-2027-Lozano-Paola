# ============================================================
# Sistema de gestión de mascotas - Programación Tradicional
# ------------------------------------------------------------
# En este enfoque se usan solo variables y funciones.
# NO se utilizan clases ni objetos: los datos de la mascota
# se guardan en variables y se pasan entre funciones.
# ============================================================


def registrar_mascota():
    """Solicita por teclado los datos de la mascota y los devuelve."""
    print("=== REGISTRO DE MASCOTA ===")
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie de la mascota: ").strip()

    # Se valida que la edad sea un número entero positivo
    while True:
        edad_texto = input("Ingrese la edad de la mascota (en años): ").strip()
        if edad_texto.isdigit():
            edad = int(edad_texto)
            break
        print("Edad no válida. Escriba un número entero, por ejemplo: 3")

    sexo = input("Ingrese el sexo de la mascota (macho/hembra): ").strip()

    # Características físicas de la mascota
    raza = input("Ingrese la raza de la mascota: ").strip()
    color = input("Ingrese el color de la mascota: ").strip()
    ojos = input("Ingrese el color de ojos de la mascota: ").strip()

    # La función devuelve todos los datos por separado
    return nombre, especie, edad, sexo, raza, color, ojos


def mostrar_mascota(nombre, especie, edad, sexo, raza, color, ojos):
    """Muestra de forma organizada la información recibida como parámetros."""
    print("\n=== INFORMACIÓN DE LA MASCOTA ===")
    print(f"Nombre  : {nombre}")
    print(f"Especie : {especie}")
    print(f"Edad    : {edad} año(s)")
    print(f"Sexo    : {sexo}")
    print(f"Raza    : {raza}")
    print(f"Color   : {color}")
    print(f"Ojos    : {ojos}")
    print("=================================")


def main():
    """Función principal que controla el flujo del programa."""
    # Variables que almacenan los datos devueltos por la función de registro
    nombre, especie, edad, sexo, raza, color, ojos = registrar_mascota()

    # Se envían las variables a la función que muestra la información
    mostrar_mascota(nombre, especie, edad, sexo, raza, color, ojos)


# Punto de inicio del programa
if __name__ == "__main__":
    main()
