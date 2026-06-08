#JECB

import pyfiglet
from colorama import init, Fore, Back, Style

# Inicializamos el autoreset para no mezclar colores
init(autoreset = True)

# 1. Título (Azul brillante)
titulo = pyfiglet.figlet_format("Ejercicio 3")
print(Fore.BLUE + Style.BRIGHT + titulo)

# Definición de la clase Persona
class Persona:

    # Constructor que asigna las variables básicas recibidas
    def __init__(self, n, e):
        self.nombre = n  # Asigna el nombre recibido
        self.edad = e  # Asigna la edad recibida

    # Método para celebrar un cumpleaños
    def cumpleaños(self):
        self.edad += 1  # Incrementa la edad en 1


# Solicita los datos al usuario directamente al crear el objeto
p = Persona(input(Fore.YELLOW + Style.BRIGHT + "⌨️ Ingrese nombre: "), int(input(Fore.YELLOW + Style.BRIGHT + "⌨️ Ingrese edad: ")))

# Llama dos veces al método cumpleaños para sumar 2 años
p.cumpleaños()
p.cumpleaños()

# Muestra el resultado con un mensaje bien formado
print(Fore.RED + Style.BRIGHT + f"🍰 {p.nombre} cumple {p.edad} años 🎉")
