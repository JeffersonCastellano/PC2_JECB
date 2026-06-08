# JECB

import pyfiglet
from colorama import init, Fore, Back, Style

# Inicializamos el autoreset para no mezclar colores
init(autoreset = True)

# 1. Título (Azul brillante)
titulo = pyfiglet.figlet_format("Ejercicio 4")
print(Fore.BLUE + Style.BRIGHT + titulo)


# Definición de la clase Calculadora
class Calculadora():

    # Constructor para recibir los dos números de las operaciones
    def __init__(self, num1, num2):
        self._num1 = num1  # Almacena el primer número
        self._num2 = num2  # Almacena el segundo número

    # Método para realizar la suma
    def suma(self):
        resultado = self._num1 + self._num2  # Suma los dos números
        print(Fore.YELLOW + Style.BRIGHT + f"➕ El resultado de la suma es: {self._num1} + {self._num2} = {resultado}")

    # Método para realizar la resta
    def resta(self):
        resultado = self._num1 - self._num2  # Resta los dos números
        print(Fore.RED + Style.BRIGHT + f"➖ El resultado de la resta es: {self._num1} - {self._num2} = {resultado}")

    # Método para realizar la división entera
    def division(self):
        resultado = self._num1 // self._num2  # División entera
        print(Fore.MAGENTA + Style.BRIGHT + f"➗ El resultado de la división es: {self._num1} // {self._num2} = {resultado}")

    # Método para realizar la multiplicación
    def multiplicacion(self):
        resultado = self._num1 * self._num2  # Multiplica los dos números
        print(Fore.CYAN + Style.BRIGHT + f"✖️ El resultado de la multiplicación es: {self._num1} * {self._num2} = {resultado}")


# Crear objetos y realizar operaciones
operacion = Calculadora(10, 5)
operacion.suma()

operacion = Calculadora(20, 5)
operacion.resta()

operacion = Calculadora(15, 3)
operacion.division()

operacion = Calculadora(8, 4)
operacion.multiplicacion()
