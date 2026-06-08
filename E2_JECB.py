# JECB

import pyfiglet
from colorama import init, Fore, Back, Style

# Inicializamos el autoreset para no mezclar colores
init(autoreset = True)

# 1. Título (Azul brillante)
titulo = pyfiglet.figlet_format("Ejercicio 2")
print(Fore.BLUE + Style.BRIGHT + titulo)

# Definición de la clase Estudiante
class Estudiante():

    # Constructor para inicializar los atributos de nombre y nota
    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota

    # Método para imprimir los datos del estudiante
    def imprimir(self):
        print(Fore.YELLOW + Style.BRIGHT + f"👤 Nombre: {self.nombre} \n📝 Nota: {self.nota}")

    # Método para evaluar si el estudiante aprobó o reprobó
    def resultados(self):
        if self.nota >= 60:
            print(Fore.GREEN + Style.BRIGHT + "🎉 ¡Has APROBADO!")
        else:
            print(Fore.RED + Style.BRIGHT + "❌ ¡Has REPROBADO!")


# Crear primer objeto Estudiante
estudiante1 = Estudiante("Jefferson", 100)
estudiante1.imprimir()
estudiante1.resultados()