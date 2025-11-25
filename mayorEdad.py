"""
Este codigo solicita el nombre y la edad del usuario,
y usa una función para determinar si es mayor o menor de edad.
"""


def es_mayor_de_edad(edad):
    """
    Determina si una persona es mayor de edad.


    Parámetros:
        edad (int): Edad ingresada por el usuario.


    Retorna:
        bool: True si es mayor de 18, False si no.
    """
    return edad >= 18






# Solicitar el nombre
nombre_usuario = input("¿Cómo te llamas? ")


# Solicitar la edad y convertir respuesta en un entero
edad_usuario = int(input("¿Cuántos años tienes? "))


print(f"\nHola {nombre_usuario}, ¡bienvenido!")


# Usar la función para verificar si es mayor de edad
if es_mayor_de_edad(edad_usuario):
    print("Eres mayor de edad, puedes continuar.")
else:
    print("Eres menor de edad, el acceso es limitado.")


