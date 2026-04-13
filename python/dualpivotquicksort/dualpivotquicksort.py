def dual_pivot_quicksort(arr, low, high):
    if low < high:
        lp, rp = partition(arr, low, high)

        dual_pivot_quicksort(arr, low, lp - 1)
        dual_pivot_quicksort(arr, lp + 1, rp - 1)
        dual_pivot_quicksort(arr, rp + 1, high)


def partition(arr, low, high):
    # Asegurar que el pivote izquierdo sea menor
    if arr[low] > arr[high]:
        arr[low], arr[high] = arr[high], arr[low]

    pivot1 = arr[low]
    pivot2 = arr[high]

    i = low + 1
    lt = low + 1
    gt = high - 1

    while i <= gt:
        if arr[i] < pivot1:
            arr[i], arr[lt] = arr[lt], arr[i]
            lt += 1
        elif arr[i] > pivot2:
            while arr[gt] > pivot2 and i < gt:
                gt -= 1
            arr[i], arr[gt] = arr[gt], arr[i]
            gt -= 1

            if arr[i] < pivot1:
                arr[i], arr[lt] = arr[lt], arr[i]
                lt += 1
        i += 1

    lt -= 1
    gt += 1

    arr[low], arr[lt] = arr[lt], arr[low]
    arr[high], arr[gt] = arr[gt], arr[high]

    return lt, gt


# Función wrapper 
def quick_sort(arr):
    dual_pivot_quicksort(arr, 0, len(arr) - 1)
    return arr