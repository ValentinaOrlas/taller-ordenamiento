import pandas as pd
import matplotlib.pyplot as plt

data = [
    # JAVA
    ["Merge Sort", "Java", 10000, 0.006],
    ["Heap Sort", "Java", 10000, 0.006],
    ["Radix Sort", "Java", 10000, 0.058],
    ["Dual-Pivot QuickSort", "Java", 10000, 0.094],
    ["Shaker Sort", "Java", 10000, 0.224],

    ["Merge Sort", "Java", 100000, 0.029],
    ["Heap Sort", "Java", 100000, 0.026],
    ["Radix Sort", "Java", 100000, 0.064],
    ["Dual-Pivot QuickSort", "Java", 100000, 0.018],
    ["Shaker Sort", "Java", 100000, 10],  # simulado

    ["Merge Sort", "Java", 1000000, 0.80],
    ["Heap Sort", "Java", 1000000, 0.48],
    ["Radix Sort", "Java", 1000000, 0.27],
    ["Dual-Pivot QuickSort", "Java", 1000000, 0.20],
    ["Shaker Sort", "Java", 1000000, 120],  # simulado

    # PYTHON
    ["Merge Sort", "Python", 10000, 0.059],
    ["Heap Sort", "Python", 10000, 0.098],
    ["Radix Sort", "Python", 10000, 0.093],
    ["Dual-Pivot QuickSort", "Python", 10000, 0.022],
    ["Shaker Sort", "Python", 10000, 14.81],

    ["Merge Sort", "Python", 100000, 2.18],
    ["Heap Sort", "Python", 100000, 1.58],
    ["Radix Sort", "Python", 100000, 1.48],
    ["Dual-Pivot QuickSort", "Python", 100000, 0.87],
    ["Shaker Sort", "Python", 100000, 90],  # simulado

    ["Merge Sort", "Python", 1000000, 7.65],
    ["Heap Sort", "Python", 1000000, 6.90],
    ["Radix Sort", "Python", 1000000, 1.50],
    ["Dual-Pivot QuickSort", "Python", 1000000, 1.20],
    ["Shaker Sort", "Python", 1000000, 180],  # simulado
]

df = pd.DataFrame(data, columns=["Algoritmo", "Lenguaje", "Tamaño", "Tiempo"])



for tamaño in [10000, 100000, 1000000]:

    df_filtrado = df[df["Tamaño"] == tamaño]

    pivot = df_filtrado.pivot(index="Algoritmo", columns="Lenguaje", values="Tiempo")

    ax = pivot.plot(kind="bar", color=["purple", "green"])

    plt.title(f"Comparación de Algoritmos ({tamaño} elementos)")
    plt.ylabel("Tiempo (segundos)")
    plt.xticks(rotation=45)

    # Mostrar valores encima de las barras
    for container in ax.containers:
        ax.bar_label(container, fmt="%.2f")

    plt.tight_layout()
    plt.show()