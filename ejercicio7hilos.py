import time
import random
import threading

def consulta_bd(i, resultados):
    t = random.randint(1, 5)
    print(f"[HILO] Consulta {i} -> {t}s")
    time.sleep(t)
    resultados[i] = t

def main():
    random.seed(0)
    inicio = time.perf_counter()

    resultados = [None] * 3
    hilos = []
    for i in range(3):
        th = threading.Thread(target=consulta_bd, args=(i, resultados))
        hilos.append(th)
        th.start()

    for th in hilos:
        th.join()

    fin = time.perf_counter()
    print("Tiempos:", resultados)
    print("Total (hilos):", round(fin - inicio, 3), "s")

if __name__ == "__main__":
    main()