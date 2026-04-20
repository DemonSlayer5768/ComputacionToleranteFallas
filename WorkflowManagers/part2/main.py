from prefect import flow, task
import requests

URL = "https://jsonplaceholder.cypress.io/posts"

@task(retries=2, retry_delay_seconds=2)
def obtener_posts():
    print("Consultando API...")
    response = requests.get(URL)

    if response.status_code != 200:
        raise Exception("Error al obtener datos")

    return response.json()[:5]  # solo 5 para ejemplo

@task
def procesar_post(post):
    titulo = post["title"]
    return titulo.upper()

@task
def guardar_resultados(resultados):
    print("\n📌 RESULTADOS PROCESADOS:")
    for r in resultados:
        print(r)

@flow
def flujo_api():
    posts = obtener_posts()

    # 👇 ejecución concurrente
    resultados = procesar_post.map(posts)

    guardar_resultados(resultados)

if __name__ == "__main__":
    flujo_api()