#JECB

import pyfiglet
from colorama import init, Fore, Back, Style

# Inicializamos el autoreset para no mezclar colores
init(autoreset = True)

# 1. Título (Azul brillante)
titulo = pyfiglet.figlet_format("Ejercicio 6")
print(Fore.BLUE + Style.BRIGHT + titulo)

# Clase base Marino
class Marino():
    def hablar(self):
        print(Fore.CYAN + Style.BRIGHT + "🐋 ¡Hola soy un animal marino!")

# Clase Pulpo que hereda de Marino (Sobrescribe el método hablar)
class Pulpo(Marino):
    def hablar(self):
        print(Fore.RED + Style.BRIGHT + "🐙 ¡Hola soy un pulpo!")

# Clase Foca que hereda de Marino (Recibe un mensaje dinámico)
class Foca(Marino):
    def hablar(self, mensaje):
        self.mensaje = mensaje
        print(f"🦭 {mensaje}")

# Instancia e interacción con Marino
marino = Marino()
marino.hablar()

# Instancia e interacción con Pulpo
pulpo = Pulpo()
pulpo.hablar()

# Instancia e interacción con Foca (Pasándole un argumento de texto)
foca = Foca()
foca.hablar(Fore.YELLOW + Style.BRIGHT + "¡Hola soy una foca!")