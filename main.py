import os
import random
import time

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
]
TIEMPO = 10            # Segundos iniciales para responder
AUMENTO_DIFICULTAD = 7   # Cada cuántos aciertos se ofrece subir la dificultad
RECORTE = 0.75        # Segundos que se restan al subir la dificultad
TIEMPO_MINIMO = 4     # El tiempo nunca baja de aquí

# Menú completo en un solo texto, usando \n para separar las líneas
MENU = ("=== JUEGO DE REFLEJOS (LOREM IPSUM EDITION)===\n"
        "1. Jugar\n"
        "2. Ver ranking\n"
        "3. Buscar puntuación\n"
        "4. Modificar puntuación\n"
        "5. Eliminar puntuación\n"
        "6. Añadir puntuación a mano\n"
        "7. Salir\n")


def limpiar_pantalla():
    """Borra la consola (cls en Windows, clear en el resto)."""
    os.system("cls" if os.name == "nt" else "clear")


def pausa():
    """Su unico uso sera una vez acabe la partida nos de la instruccion para poder volver al menu y no quedarnos estancados"""
    input("\nPulsa ENTER para volver al menú...")


def jugar():
    """Vamos a usar un contador que cuando cumplamos nuestro objetivo, aumente dentro de un limite de tiempo impuesto arriba en el codigo"""
    contador = 0  # Aciertos de esta partida
    limite = TIEMPO  

    while True:
        palabra = random.choice(PALABRAS) #Elegimos una palabra random de la lista de palabras de arriba

        
        limpiar_pantalla() #Limpiamos la pantalla con la funcion mencionada anteriormente
        print(f"Aciertos:\n {contador}\n\nPrepárate...")
        time.sleep(random.uniform(2, 7))  # Tiempo de espera aleatorio antes de que empiece el juego

        
        limpiar_pantalla() #(de nuevo) limpiamos la pantalla
        inicio = time.time()
        respuesta = input(f"Aciertos: {contador}  |  Tiempo: {limite:.2f}s\n\n"
                          f">>> Escribe: {palabra}\n> ")
        tardado = time.time() - inicio

        if tardado > limite or respuesta.strip().lower() != palabra:
            break
        contador += 1

        # Funcion que calcula si hemos superado la ronda o no
        if contador % AUMENTO_DIFICULTAD == 0 and limite > TIEMPO_MINIMO:
            nuevo = max(limite - RECORTE, TIEMPO_MINIMO)
            pregunta = (f"\n¡{contador} aciertos! ¿Quieres subir la dificultad?\n"
                        f"Tiempo: {limite:.2f}s -> {nuevo:.2f}s (s/n): ")
            eleccion = input(pregunta).strip().lower()
            if eleccion == "s":
                limite = nuevo
                print(f"\nDificultad subida. Nuevo tiempo: {limite:.2f}s")
            else:
                print(f"\nSigues con {limite:.2f}s")
            time.sleep(1.2) 

    print(f"\n¡Has perdido! Aciertos: {contador}")
    return contador


def insertar_elemento(datos, puntos=None):
   


def buscar_elemento(datos):
    


def modificar_elemento(datos):
   


def eliminar_elemento(datos):
    


def mostrar_todos(datos):
   


def main():
    """Bucle del menú: se repite hasta que el usuario elige salir."""
    datos = []  # Aquí se guardan las puntuaciones

    while True:
        limpiar_pantalla()
        opcion = input(MENU + "\nElige una opción: ").strip()
        limpiar_pantalla()

        if opcion == "1":
            puntos = jugar()
            if input("¿Guardar en el ranking? (s/n): ").strip().lower() == "s":
                insertar_elemento(datos, puntos)
        elif opcion == "2":
            mostrar_todos(datos)
        elif opcion == "3":
            buscar_elemento(datos)
        elif opcion == "4":
            modificar_elemento(datos)
        elif opcion == "5":
            eliminar_elemento(datos)
        elif opcion == "6":
            insertar_elemento(datos)
        elif opcion == "7":
            print("¡Hasta pronto!")
            break
        else:
            print("Opción no válida.")

        pausa()  # Para que dé tiempo a leer antes de limpiar la pantalla


if __name__ == "__main__":
    main()
