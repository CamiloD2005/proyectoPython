import time
import random
import os #añadido para poder limpiar pantalla cuando se juega

PALABRAS = [
    "lorem", "ipsum", "dolor", "sit", "amet",
    "consectetur", "adipiscing", "elit", "sed", "eiusmod",
    "tempor", "incididunt", "labore", "dolore", "magna",
    "aliqua", "enim", "minim", "veniam", "quis",
    "nostrud", "exercitation", "ullamco", "laboris", "nisi",
    "aliquip", "commodo", "consequat", "duis", "aute",
    "irure", "reprehenderit", "voluptate", "velit", "esse",
    "cillum", "fugiat", "nulla", "pariatur", "excepteur",
    "sint", "occaecat", "cupidatat", "non", "proident",
    "sunt", "culpa", "qui", "officia", "deserunt",
] #Palabras cambiadas porque era demasiado rollo implementar todo, mejor usar lorem ipsum como base

TIEMPO = 6           # Segundos iniciales para responder
ACIERTOS_SUBIDA = 7   # Cada cuántos aciertos se ofrece subir la dificultad
RECORTE = 0.5        # Segundos que se restan al subir la dificultad
TIEMPO_MINIMO = 2     # El tiempo nunca baja de aquí

# Menú completo en un solo texto, usando \n para separar las líneas
MENU = ("=== JUEGO DE REFLEJOS ===\n"
        "1. Jugar\n"
        "2. Ver ranking\n"
        "3. Buscar puntuación\n"
        "4. Modificar puntuación\n"
        "5. Eliminar puntuación\n"
        "6. Añadir puntuación a mano\n"
        "7. Salir\n")

def limpiar_pantalla():
    #Borrado de consola (segun he leido se escbire cls en Windows, y se escribe clear en el resto).
    os.system("cls" if os.name == "nt" else "clear")

MENU = ("=== JUEGO DE REFLEJOS ===\n"
        "1. Jugar\n"
        "2. Ver ranking\n"
        "3. Buscar puntuación\n"
        "4. Modificar puntuación\n"
        "5. Eliminar puntuación\n"
        "6. Añadir puntuación a mano\n"
        "7. Salir\n")
