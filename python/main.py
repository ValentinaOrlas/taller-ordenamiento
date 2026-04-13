import time
import csv
from merge_sort.mergesort import merge_sort
from heap_sort.heapsort import heap_sort
from leerdatos import leer_datos
from radix_sort.radixsort import radix_sort
from dualpivotquicksort.dualpivotquicksort import quick_sort
from shaker_sort.shaker_sort import shaker_sort


def medir_tiempo(algoritmo, nombre, ruta_archivo, tamaño):
    datos = leer_datos(ruta_archivo)
    copia = datos.copy()

    inicio = time.time()
    algoritmo(copia)
    fin = time.time()

    tiempo = fin - inicio

    print(f"{nombre} - {tamaño}: {tiempo:.4f} s")

    return tiempo


def guardar_resultados(resultados):
    with open("resultados.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Algoritmo", "Lenguaje", "Tamaño", "Tiempo"])

        for fila in resultados:
            writer.writerow(fila)


def main():
    resultados = []

    pruebas = [
        ("10,000", "../data/datos10000.txt"),
        ("100,000", "../data/datos100000.txt"),
        ("1,000,000", "../data/datos1000000.txt")
    ]

    for tamaño, ruta in pruebas:
        t1 = medir_tiempo(merge_sort, "Merge Sort", ruta, tamaño)
        resultados.append(["Merge Sort", "Python", tamaño, t1])

        t2 = medir_tiempo(heap_sort, "Heap Sort", ruta, tamaño)
        resultados.append(["Heap Sort", "Python", tamaño, t2])

        t3 = medir_tiempo(radix_sort, "Radix Sort", ruta, tamaño)
        resultados.append(["Radix Sort", "Python", tamaño, t3])

        t4 = medir_tiempo(quick_sort, "Dual-Pivot QuickSort", ruta, tamaño)
        resultados.append(["Dual-Pivot QuickSort", "Python", tamaño, t4])
        
        # t5 = medir_tiempo(shaker_sort, "Shaker Sort", ruta, tamaño)
        # resultados.append(["Shaker Sort", "Python", tamaño, t4])


    guardar_resultados(resultados)


if __name__ == "__main__":
    main()