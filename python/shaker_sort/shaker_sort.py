def shaker_sort(arr):
    n = len(arr)
    inicio = 0
    fin = n - 1
    intercambio = True

    while intercambio:
        intercambio = False

        # recorrido izquierda a derecha
        for i in range(inicio, fin):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                intercambio = True

        if not intercambio:
            break

        intercambio = False
        fin -= 1

        # recorrido derecha a izquierda
        for i in range(fin, inicio, -1):
            if arr[i] < arr[i - 1]:
                arr[i], arr[i - 1] = arr[i - 1], arr[i]
                intercambio = True

        inicio += 1

    return arr