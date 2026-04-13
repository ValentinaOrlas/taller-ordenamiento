import java.io.FileWriter;
import java.io.IOException;
import java.util.ArrayList;
import java.util.List;


public class Main {

    // 🔹 Función para medir tiempo
    public static double medir(Runnable algoritmo) {
        long inicio = System.nanoTime();
        algoritmo.run();
        long fin = System.nanoTime();

        return (fin - inicio) / 1e9; // segundos
    }

    //Guardar CSV
    public static void guardarCSV(List<String[]> resultados) throws IOException {

    try (FileWriter writer = new FileWriter("resultados_java.csv")) {

        writer.append("Algoritmo,Lenguaje,Tamaño,Tiempo\n");

        for (String[] fila : resultados) {
            writer.append(String.join(",", fila));
            writer.append("\n");
        }
    }
}

    public static void main(String[] args) throws IOException {

        List<String[]> resultados = new ArrayList<>();

        String[] rutas = {
            "../data/datos10000.txt",
            "../data/datos100000.txt",
            "../data/datos1000000.txt"
        };

        String[] tamaños = {"10,000", "100,000", "1,000,000"};

        for (int i = 0; i < rutas.length; i++) {

            int[] datos = LeerDatos.leer(rutas[i]);

            //Merge Sort
            int[] copia1 = datos.clone();
            double t1 = medir(() -> MergeSort.mergeSort(copia1, 0, copia1.length - 1));
            System.out.println("Merge Sort - " + tamaños[i] + ": " + t1);
            resultados.add(new String[]{"Merge Sort", "Java", tamaños[i], String.valueOf(t1)});

            //Heap Sort
            int[] copia2 = datos.clone();
            double t2 = medir(() -> HeapSort.heapSort(copia2));
            System.out.println("Heap Sort - " + tamaños[i] + ": " + t2);
            resultados.add(new String[]{"Heap Sort", "Java", tamaños[i], String.valueOf(t2)});

            //Radix Sort
            int[] copia3 = datos.clone();
            double t3 = medir(() -> RadixSort.radixSort(copia3));
            System.out.println("Radix Sort - " + tamaños[i] + ": " + t3);
            resultados.add(new String[]{"Radix Sort", "Java", tamaños[i], String.valueOf(t3)});

            //Dual-Pivot QuickSort
            int[] copia4 = datos.clone();
            double t4 = medir(() -> DualPivotQuickSort.quickSort(copia4, 0, copia4.length - 1));
            System.out.println("Dual-Pivot QuickSort - " + tamaños[i] + ": " + t4);
            resultados.add(new String[]{"Dual-Pivot QuickSort", "Java", tamaños[i], String.valueOf(t4)});

            //Shaker Sort (solo 10k)
            
            int[] copia5 = datos.clone();
            double t5 = medir(() -> ShakerSort.shakerSort(copia5));
            System.out.println("Shaker Sort - " + tamaños[i] + ": " + t5);
            resultados.add(new String[]{"Shaker Sort", "Java", tamaños[i], String.valueOf(t5)});
            
        }

        guardarCSV(resultados);

        System.out.println("\n✅ Resultados guardados en resultados_java.csv");
    }
}