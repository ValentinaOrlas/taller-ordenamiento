def counting_sort(arr, exp):
    n = len(arr)

    salida = [0] * n
    conteo = [0] * 10  # dígitos 0-9

    # Contar ocurrencias
    for i in range(n):
        index = (arr[i] // exp) % 10
        conteo[index] += 1

    # Acumular posiciones
    for i in range(1, 10):
        conteo[i] += conteo[i - 1]

    # Construir arreglo ordenado
    i = n - 1
    while i >= 0:
        index = (arr[i] // exp) % 10
        salida[conteo[index] - 1] = arr[i]
        conteo[index] -= 1
        i -= 1

    # Copiar resultado
    for i in range(n):
        arr[i] = salida[i]


def radix_sort(arr):
    maximo = max(arr)

    exp = 1
    while maximo // exp > 0:
        counting_sort(arr, exp)
        exp *= 10

    return arr