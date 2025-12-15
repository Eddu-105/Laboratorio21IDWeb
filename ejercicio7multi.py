import time
import random
from multiprocessing import Pool

def consulta_bd(i):
    t = random.randint(1, 5)
    print(f"[PROC] Consulta {i} -> {t}s")
    time.sleep(t)
    return t

def main():
    random.seed(0)
    inicio = time.perf_counter()

    with Pool(processes=3) as pool:
        resultados = pool.map(consulta_bd, [0, 1, 2])

    fin = time.perf_counter()
    print("Tiempos:", resultados)
    print("Total (procesos):", round(fin - inicio, 3), "s")

if __name__ == "__main__":
    main()