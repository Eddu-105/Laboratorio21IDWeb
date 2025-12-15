import asyncio
import random
import time

async def consulta_bd(i):
    t = random.randint(1, 5)
    print(f"[ASYNC] Consulta {i} -> {t}s")
    await asyncio.sleep(t)
    return t

async def main():
    random.seed(0)
    inicio = time.perf_counter()

    tareas = [consulta_bd(i) for i in range(3)]
    resultados = await asyncio.gather(*tareas)

    fin = time.perf_counter()
    print("Tiempos:", resultados)
    print("Total (asyncio):", round(fin - inicio, 3), "s")

if __name__ == "__main__":
    asyncio.run(main())