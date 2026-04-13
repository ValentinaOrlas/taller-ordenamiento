def leer_datos(ruta):
    with open(ruta, "r") as f:
        return [int(line.strip()) for line in f]