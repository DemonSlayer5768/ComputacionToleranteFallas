import asyncio

async def tarea(nombre, tiempo):
    print(f"Iniciando {nombre}")
    await asyncio.sleep(tiempo)  # Simula operación I/O (espera)
    print(f"Finalizando {nombre}")

async def main():
    tareas = [
        tarea("Tarea 1", 2),
        tarea("Tarea 2", 1),
        tarea("Tarea 3", 3),
    ]

    await asyncio.gather(*tareas)

if __name__ == "__main__":
    asyncio.run(main())