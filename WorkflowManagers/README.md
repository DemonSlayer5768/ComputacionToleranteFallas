# Workflow Managers con Prefect

Este proyecto demuestra dos ejemplos progresivos de orquestación de flujos de trabajo usando **Prefect**, una herramienta de automatización tolerante a fallas en Python.

## 📋 Contenido

- **part1**: Flujo básico de procesamiento de datos
- **part2**: Flujo avanzado con API externa y procesamiento concurrente

---

## 📦 Requisitos

```bash
pip install prefect requests
```

---

## 📂 Part 1: Flujo Básico

**Ubicación:** `part1/main.py`

### Descripción

Este es un ejemplo introductorio que demuestra los conceptos fundamentales de Prefect:

1. **Obtener datos**: Genera una lista de números aleatorios
2. **Procesar datos**: Multiplica cada número por 2
3. **Guardar resultados**: Imprime los resultados procesados

### Características

- ✅ Uso básico de `@task` y `@flow`
- ✅ Ejecución secuencial de tareas
- ✅ Manejo simple de datos

### Código Principal

```python
from prefect import flow, task
import random
import time

@task
def obtener_datos():
    """Genera datos aleatorios"""
    print("Obteniendo datos...")
    time.sleep(1)
    return [random.randint(1, 100) for _ in range(5)]

@task
def procesar_dato(dato):
    """Multiplica cada dato por 2"""
    print(f"Procesando: {dato}")
    time.sleep(1)
    return dato * 2

@task
def guardar_resultados(resultados):
    """Imprime los resultados"""
    print("Resultados:", resultados)

@flow
def flujo_principal():
    """Orquesta el flujo de trabajo"""
    datos = obtener_datos()
    resultados = [procesar_dato(d) for d in datos]
    guardar_resultados(resultados)
```

### Ejecución

```bash
cd part1
python main.py
```

### Salida Esperada

```
Obteniendo datos...
Procesando: 45
Procesando: 78
Procesando: 23
Procesando: 92
Procesando: 56
Resultados: [90, 156, 46, 184, 112]
```

---

## 🚀 Part 2: Flujo Avanzado con API y Procesamiento Concurrente

**Ubicación:** `part2/main.py`

### Descripción

Este ejemplo implementa conceptos más avanzados:

1. **Obtener posts de una API**: Consulta JSONPlaceholder con reintentos automáticos
2. **Procesar en paralelo**: Transforma títulos a mayúsculas de forma concurrente
3. **Guardar resultados**: Imprime los títulos procesados

### Características

- ✅ Integración con APIs externas
- ✅ **Reintentos automáticos** (`retries=2, retry_delay_seconds=2`)
- ✅ **Procesamiento concurrente** usando `.map()`
- ✅ Manejo de errores y excepciones
- ✅ Tolerancia a fallas

### Código Principal

```python
from prefect import flow, task
import requests

URL = "https://jsonplaceholder.cypress.io/posts"

@task(retries=2, retry_delay_seconds=2)
def obtener_posts():
    """Consulta la API con reintentos automáticos"""
    print("Consultando API...")
    response = requests.get(URL)

    if response.status_code != 200:
        raise Exception("Error al obtener datos")

    return response.json()[:5]  # Solo 5 posts

@task
def procesar_post(post):
    """Convierte el título a mayúsculas"""
    titulo = post["title"]
    return titulo.upper()

@task
def guardar_resultados(resultados):
    """Imprime los resultados procesados"""
    print("\n📌 RESULTADOS PROCESADOS:")
    for r in resultados:
        print(r)

@flow
def flujo_api():
    """Orquesta el flujo con procesamiento concurrente"""
    posts = obtener_posts()
    resultados = procesar_post.map(posts)  # Ejecución concurrente
    guardar_resultados(resultados)
```

### Ejecución

```bash
cd part2
python main.py
```

### Salida Esperada

```
Consultando API...

📌 RESULTADOS PROCESADOS:
SUNT AUTEM ALIQUID EXPEDITA DISTINCTIO DOLORES
QUI EST ESSE
QUAM EXERCITATIONEM SINT QUIA
OMNIS DOLOREM QUAM QUAERAT VOLUPTATEM UNDE
DOLOREM LABORIOSAM QUIA EXERCITATIONEM
```

---

## 🔑 Conceptos Clave de Prefect

### @task

Decora funciones individuales que serán monitoreadas y ejecutadas por Prefect.

```python
@task
def mi_tarea():
    return "resultado"
```

### @flow

Define el flujo de trabajo que orquesta múltiples tareas.

```python
@flow
def mi_flujo():
    resultado = mi_tarea()
    return resultado
```

### Reintentos

Permite que una tarea se reintente automáticamente ante fallos:

```python
@task(retries=2, retry_delay_seconds=2)
def tarea_con_reintentos():
    pass
```

### Procesamiento Concurrente (.map())

Ejecuta la misma tarea sobre múltiples elementos en paralelo:

```python
resultados = procesar_post.map(posts)  # Ejecuta en paralelo
```

---

## 📊 Comparativa

| Aspecto           | Part 1              | Part 2             |
| ----------------- | ------------------- | ------------------ |
| Complejidad       | ⭐ Básica           | ⭐⭐⭐ Avanzada    |
| Fuente de datos   | Generada localmente | API externa        |
| Reintentos        | ❌ No               | ✅ Sí (2 intentos) |
| Procesamiento     | Secuencial          | Concurrente        |
| Manejo de errores | Básico              | Avanzado           |

---

## 🛠️ Próximos Pasos

1. Instala Prefect Server para monitorear flujos: `prefect server start`
2. Experimenta modificando los parámetros de reintentos y concurrencia
3. Integra bases de datos para persistencia de resultados
4. Programa ejecuciones periódicas con Prefect Deployments

---

## 📚 Recursos

- [Documentación oficial de Prefect](https://docs.prefect.io/)
- [JSONPlaceholder API](https://jsonplaceholder.typicode.com/)
- Concepto clave: **"Task Failed Successfully"** - Los errores no rompen el sistema

---

## 📝 Notas

- Ambos ejemplos están diseñados para fines educativos
- Part 1 introduce conceptos; Part 2 amplía con características avanzadas
- Los tiempos de ejecución incluyen delays (`time.sleep()`) para simular operaciones reales
