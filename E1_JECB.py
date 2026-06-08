# JECB
# Crear una clase Alumno con nombre y promedio en Python

import pyfiglet
from colorama import init, Fore, Back, Style

# Inicializamos el autoreset para no mezclar colores
init(autoreset = True)

# 1. Título (Azul brillante)
titulo = pyfiglet.figlet_format("Ejercicio 1")
print(Fore.BLUE + Style.BRIGHT + titulo)

# Se define la clase llamada Alumno
class Alumno:

    # Método constructor que se ejecuta automáticamente al crear un nuevo objeto
    def __init__(self, nombre, promedio):
        # Se crea un atributo llamado 'nombre' y se le asigna el valor recibido por parámetro
        self.nombre = nombre
        # Se crea un atributo llamado 'promedio' y se le asigna el valor recibido por parámetro
        self.promedio = promedio

    # Método para obtener el nombre del alumno (getter)
    def obtener_nombre(self):
        # 👤 Devuelve el nombre almacenado en el atributo
        return self.nombre

        # Método para obtener el promedio del alumno (getter)

    def obtener_promedio(self):
        # Devuelve el promedio almacenado
        return self.promedio

        # Método para modificar el promedio del alumno (setter)

    def cambiar_promedio(self, nuevo_promedio):
        # Se actualiza el valor del atributo 'promedio'
        self.promedio = nuevo_promedio

    # Ejemplo de uso (para ver los emojis en acción al imprimir):
# Creamos un alumno
alumno1 = Alumno("Carlos", 8.5)

# Mostramos los datos iniciales
print(Fore.YELLOW + Style.BRIGHT + f"👤 Alumno: {alumno1.obtener_nombre()}")
print(Fore.YELLOW + Style.BRIGHT + f"📊 Promedio inicial: {alumno1.obtener_promedio()} 💯")

# Modificamos el promedio
alumno1.cambiar_promedio(9.2)
print(Fore.RED + Style.BRIGHT + f"✏️ ¡Promedio actualizado! Nuevo promedio: {alumno1.obtener_promedio()} 🎉")

# Se solicita al usuario que ingrese el promedio del alumno, convirtiéndolo a float
nombre_ingresado = input(Fore.CYAN + Style.BRIGHT + "⌨️ Ingrese el nombre del alumno: ")
promedio_ingresado = float(input(Fore.CYAN + Style.BRIGHT + "⌨️ Ingrese el promedio del alumno: "))

# Se crea un objeto de la clase Alumno con los datos ingresados por el usuario
alumno1 = Alumno(nombre_ingresado, promedio_ingresado)

# Se muestra el nombre del alumno usando el método obtener_nombre()
print(Fore.MAGENTA + Style.BRIGHT + "👤 Nombre del alumno:", alumno1.obtener_nombre())

# Se muestra el promedio del alumno usando el método obtener_promedio()
print(Fore.MAGENTA + Style.BRIGHT + "📊 Promedio del alumno:", alumno1.obtener_promedio())

# Se solicita un nuevo promedio al usuario para modificar el dato existente
nuevo_promedio = float(input(Fore.MAGENTA + Style.BRIGHT + "⌨️ Ingrese un nuevo promedio para el alumno: "))

# Se llama al método cambiar_promedio para actualizar el promedio del alumno
alumno1.cambiar_promedio(nuevo_promedio)

# Se muestra el nuevo promedio actualizado
print(Fore.YELLOW + Style.BRIGHT + "✨ Nuevo promedio actualizado:", alumno1.obtener_promedio())