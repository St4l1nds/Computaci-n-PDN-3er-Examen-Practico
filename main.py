from fastapi import FastAPI
import random
import time
import os
import sys

# Aumenta el límite de recursión por seguridad para Quick Sort / Merge Sort
# con tamaños grandes de lista (n = 5000).
sys.setrecursionlimit(20000)

app = FastAPI(
    title="API de Algoritmos de Ordenamiento",
    description="API para ejecutar algoritmos de ordenamiento y medir tiempos de ejecución.",
    version="1.0"
)


# 1. Bubble Sort
def bubble_sort(lista):
    arr = lista.copy()
    n = len(arr)

    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                temp = arr[j]
                arr[j] = arr[j + 1]
                arr[j + 1] = temp

    return arr


# 2. Selection Sort
def selection_sort(lista):
    arr = lista.copy()
    n = len(arr)

    for i in range(n):
        indice_menor = i

        for j in range(i + 1, n):
            if arr[j] < arr[indice_menor]:
                indice_menor = j

        temp = arr[i]
        arr[i] = arr[indice_menor]
        arr[indice_menor] = temp

    return arr


# 3. Insertion Sort
def insertion_sort(lista):
    arr = lista.copy()

    for i in range(1, len(arr)):
        valor_actual = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > valor_actual:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = valor_actual

    return arr


# 4. Quick Sort
def quick_sort(lista):
    arr = lista.copy()

    if len(arr) <= 1:
        return arr

    pivote = arr[len(arr) // 2]
    menores = []
    iguales = []
    mayores = []

    for numero in arr:
        if numero < pivote:
            menores.append(numero)
        elif numero == pivote:
            iguales.append(numero)
        else:
            mayores.append(numero)

    return quick_sort(menores) + iguales + quick_sort(mayores)


# 5. Merge Sort
def merge_sort(lista):
    arr = lista.copy()

    if len(arr) <= 1:
        return arr

    mitad = len(arr) // 2
    izquierda = merge_sort(arr[:mitad])
    derecha = merge_sort(arr[mitad:])

    return unir_listas(izquierda, derecha)


def unir_listas(izquierda, derecha):
    resultado = []
    i = 0
    j = 0

    while i < len(izquierda) and j < len(derecha):
        if izquierda[i] < derecha[j]:
            resultado.append(izquierda[i])
            i += 1
        else:
            resultado.append(derecha[j])
            j += 1

    while i < len(izquierda):
        resultado.append(izquierda[i])
        i += 1

    while j < len(derecha):
        resultado.append(derecha[j])
        j += 1

    return resultado


# Función para medir el tiempo de cada algoritmo
def medir_tiempo(nombre_algoritmo, funcion, lista):
    inicio = time.perf_counter()
    lista_ordenada = funcion(lista)
    fin = time.perf_counter()

    tiempo_ms = (fin - inicio) * 1000

    return {
        "algoritmo": nombre_algoritmo,
        "tiempo_ms": round(tiempo_ms, 4),
        "cantidad_valores": len(lista_ordenada),
        "primeros_10_valores_ordenados": lista_ordenada[:10]
    }


@app.get("/")
def inicio():
    return {
        "mensaje": "API de algoritmos de ordenamiento funcionando correctamente.",
        "uso": "Ingrese a /ordenar?n=100, /ordenar?n=1000 o /ordenar?n=5000"
    }


@app.get("/ordenar")
def ordenar(n: int = 100):
    if n <= 0:
        return {
            "error": "El valor de n debe ser mayor a 0."
        }

    # Generar lista de n números enteros aleatorios
    lista_original = []

    for i in range(n):
        numero = random.randint(1, 10000)
        lista_original.append(numero)

    resultados = []

    resultados.append(medir_tiempo("Bubble Sort", bubble_sort, lista_original))
    resultados.append(medir_tiempo("Selection Sort", selection_sort, lista_original))
    resultados.append(medir_tiempo("Insertion Sort", insertion_sort, lista_original))
    resultados.append(medir_tiempo("Quick Sort", quick_sort, lista_original))
    resultados.append(medir_tiempo("Merge Sort", merge_sort, lista_original))

    return {
        "cantidad_numeros_generados": n,
        "primeros_10_valores_originales": lista_original[:10],
        "resultados": resultados
    }


# Permite ejecutar la app localmente con: python main.py
# y respeta el puerto que asigne Azure mediante la variable de entorno PORT.
if __name__ == "__main__":
    import uvicorn

    puerto = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=puerto)