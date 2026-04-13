public class DualPivotQuickSort {

    public static void quickSort(int[] arr, int low, int high) {
        if (low < high) {
            int[] pivots = partition(arr, low, high);

            quickSort(arr, low, pivots[0] - 1);
            quickSort(arr, pivots[0] + 1, pivots[1] - 1);
            quickSort(arr, pivots[1] + 1, high);
        }
    }

    private static int[] partition(int[] arr, int low, int high) {
        if (arr[low] > arr[high]) {
            int temp = arr[low];
            arr[low] = arr[high];
            arr[high] = temp;
        }

        int pivot1 = arr[low];
        int pivot2 = arr[high];

        int i = low + 1, lt = low + 1, gt = high - 1;

        while (i <= gt) {
            if (arr[i] < pivot1) {
                swap(arr, i++, lt++);
            } else if (arr[i] > pivot2) {
                swap(arr, i, gt--);
            } else {
                i++;
            }
        }

        swap(arr, low, --lt);
        swap(arr, high, ++gt);

        return new int[]{lt, gt};
    }

    private static void swap(int[] arr, int i, int j) {
        int temp = arr[i];
        arr[i] = arr[j];
        arr[j] = temp;
    }
}