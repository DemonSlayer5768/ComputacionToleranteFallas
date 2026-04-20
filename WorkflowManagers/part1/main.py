#pip install prefect

from prefect import flow, task
import random
import time

@task
def obtener_datos():
    print("Obteniendo datos...")
    time.sleep(1)
    return [random.randint(1, 100) for _ in range(5)]

@task
def procesar_dato(dato):
    print(f"Procesando: {dato}")
    time.sleep(1)
    return dato * 2

@task
def guardar_resultados(resultados):
    print("Resultados:", resultados)

@flow
def flujo_principal():
    datos = obtener_datos()

    resultados = []
    for d in datos:
        resultados.append(procesar_dato(d))

    guardar_resultados(resultados)

if __name__ == "__main__":
    flujo_principal()