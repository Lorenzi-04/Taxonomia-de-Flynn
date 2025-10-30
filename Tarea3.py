import numpy as np
import threading
import time

# Modelo SISD (Single Instruction, Single Data)
def sisd():
    print("=== SISD (Single Instruction, Single Data) ===")

    datos = [2, 4, 6, 8]
    resultado = []

    # Se procesa un dato a la vez (modo secuencial)
    for d in datos:
        r = d * 2
        resultado.append(r)
        print(f"Procesando {d} -> {r}")
        time.sleep(0.3)  # Pequeña pausa para simular tiempo de ejecución

    print("Resultado final SISD:", resultado)
    print("-------------------------------------------------\n")


# Modelo SIMD (Single Instruction, Multiple Data)
def simd():
    print("=== SIMD (Single Instruction, Multiple Data) ===")

    datos = np.array([2, 4, 6, 8])
    print("Datos originales:", datos)

    # La misma instrucción se aplica a todos los datos al mismo tiempo
    resultado = datos * 2
    print("Resultado SIMD:", resultado)

    print("-------------------------------------------------\n")


# Modelo MISD (Multiple Instruction, Single Data)
def misd():
    print("=== MISD (Multiple Instruction, Single Data) ===")

    dato = 5  # Un solo dato

    # Distintas operaciones sobre el mismo valor
    resultado1 = dato + 10
    resultado2 = dato ** 2
    resultado3 = dato - 3

    print(f"Dato original: {dato}")
    print(f"Operación 1 (sumar 10): {resultado1}")
    print(f"Operación 2 (elevar al cuadrado): {resultado2}")
    print(f"Operación 3 (restar 3): {resultado3}")

    print("-------------------------------------------------\n")


# Modelo MIMD (Multiple Instruction, Multiple Data)
def tarea_cuadrado(datos):
    print(f"\nTarea 1 - Elevar al cuadrado: {datos}")
    resultado = [d ** 2 for d in datos]
    print("Resultado tarea 1:", resultado)

def tarea_multiplicar(datos):
    print(f"\nTarea 2 - Multiplicar por 10: {datos}")
    resultado = [d * 10 for d in datos]
    print("Resultado tarea 2:", resultado)

def mimd():
    print("=== MIMD (Multiple Instruction, Multiple Data) ===")

    datos1 = [1, 2, 3, 4]
    datos2 = [5, 6, 7, 8]

    # Se crean dos hilos que harán tareas distintas al mismo tiempo
    hilo1 = threading.Thread(target=tarea_cuadrado, args=(datos1,))
    hilo2 = threading.Thread(target=tarea_multiplicar, args=(datos2,))

    hilo1.start()
    hilo2.start()

    hilo1.join()
    hilo2.join()

    print("\nProcesamiento MIMD completado.")
    print("-------------------------------------------------\n")


# Función main
def main():
    print("\n==============================")
    print(" SIMULACIÓN TAXONOMÍA DE FLYNN")
    print("==============================\n")

    sisd()
    simd()
    misd()
    mimd()

    print("Simulación completada con éxito.")


if __name__ == "__main__":
    main()
