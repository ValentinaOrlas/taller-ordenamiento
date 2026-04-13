import java.io.*;
import java.util.*;

public class LeerDatos {

    public static int[] leer(String ruta) throws IOException {
        List<Integer> lista = new ArrayList<>();

        try (BufferedReader br = new BufferedReader(new FileReader(ruta))) {
            String linea;

            while ((linea = br.readLine()) != null) {
                lista.add(Integer.parseInt(linea.trim()));
            }
        }

        return lista.stream().mapToInt(Integer::intValue).toArray();
    }
}