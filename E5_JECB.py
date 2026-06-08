# JECB

import pyfiglet
from colorama import init, Fore, Back, Style

# Inicializamos el autoreset para no mezclar colores
init(autoreset = True)

# 1. Título (Azul brillante)
titulo = pyfiglet.figlet_format("Ejercicio 5")
print(Fore.BLUE + Style.BRIGHT + titulo)

# Clase base Fabrica
class Fabrica():

    # Constructor base para las propiedades generales
    def __init__(self, llantas, color, precio):
        self._llantas = llantas
        self._color = color
        self._precio = precio


# Clase Moto que hereda de Fabrica
class Moto(Fabrica):
    def cantidad(self):
        print(Fore.YELLOW + Style.BRIGHT + "🏍️ La cantidad de llantas: {}\n🎨 El color es: {}\n💰 El precio es: {}".format(
            self._llantas, self._color, self._precio))


# Clase Carro que hereda de Fabrica
class Carro(Fabrica):
    def cantidad(self):
        print(Fore.YELLOW + Style.BRIGHT + "🚗 La cantidad de llantas: {}\n🎨 El color es: {}\n💰 El precio es: {}".format(
            self._llantas, self._color, self._precio))


# Crear objeto tipo Moto
print(Fore.RED + Style.BRIGHT + "⚙️ OBJETO = moto")
moto = Moto(2, "Gris", "Q.200")
moto.cantidad()

# Crear objeto tipo Carro
print(Fore.RED + Style.BRIGHT + "\n⚙️ OBJETO = carro")
carro = Carro(4, "Negro", "Q.600")
carro.cantidad()
