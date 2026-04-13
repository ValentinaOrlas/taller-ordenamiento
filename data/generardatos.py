import random

def generar_archivo(nombre, cantidad):
    with open(nombre, "w") as f:
        for _ in range(cantidad):
            numero = random.randint(10000000, 99999999)  # 8 dígitos
            f.write(str(numero) + "\n")

generar_archivo("datos10000.txt", 10000)
generar_archivo("datos100000.txt", 100000)
generar_archivo("datos1000000.txt", 1000000)