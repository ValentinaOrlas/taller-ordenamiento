public class ShakerSort {

    public static void shakerSort(int[] arr) {
        int inicio = 0;
        int fin = arr.length - 1;
        boolean swapped = true;

        while (swapped) {
            swapped = false;

            for (int i = inicio; i < fin; i++) {
                if (arr[i] > arr[i + 1]) {
                    swap(arr, i, i + 1);
                    swapped = true;
                }
            }

            if (!swapped) break;

            swapped = false;
            fin--;

            for (int i = fin; i > inicio; i--) {
                if (arr[i] < arr[i - 1]) {
                    swap(arr, i, i - 1);
                    swapped = true;
                }
            }

            inicio++;
        }
    }

    private static void swap(int[] arr, int i, int j) {
        int temp = arr[i];
        arr[i] = arr[j];
        arr[j] = temp;
    }
}