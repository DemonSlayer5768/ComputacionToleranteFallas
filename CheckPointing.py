import pickle
import os
import time

ARCHIVO_CHECKPOINT = "estado.pkl"

def guardar_estado(estado):
    with open(ARCHIVO_CHECKPOINT, "wb") as f:
        pickle.dump(estado, f)

def cargar_estado():
    if os.path.exists(ARCHIVO_CHECKPOINT):
        with open(ARCHIVO_CHECKPOINT, "rb") as f:
            return pickle.load(f)
    return None

def proceso_largo():
    estado = cargar_estado()

    if estado is None:
        print("Iniciando proceso desde cero...")
        contador = 0
    else:
        contador = estado["contador"]
        print(f"Restaurando desde el contador = {contador}")

    try:
        while contador < 10:
            print(f"Procesando: {contador}")
            time.sleep(1)  # Simula trabajo

            contador += 1

            # Guardar checkpoint
            guardar_estado({"contador": contador})

            # Simulación de fallo
            if contador == 5:
                raise Exception("Fallo simulado")

    except Exception as e:
        print(f"Error detectado: {e}")
        print("Estado guardado. Puedes reiniciar el programa.")

    else:
        print("Proceso completado correctamente.")
        os.remove(ARCHIVO_CHECKPOINT)

if __name__ == "__main__":
    proceso_largo()