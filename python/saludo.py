import os

# Lee el nombre desde una variable de entorno, por defecto "Hola mundo"
nombre = os.getenv("NOMBRE_PERSONA", "Hola mundo")

if nombre == "Hola mundo":
    print(nombre)
else:
    print(f"Hola {nombre}")
