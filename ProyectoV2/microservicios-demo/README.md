# Microservicios Demo - Computación Tolerante a Fallos

Este proyecto es una demostración de arquitectura de microservicios con enfoque en tolerancia a fallos, usando Docker, Kubernetes y herramientas de chaos engineering.

## Descripción

Sistema de tres microservicios interconectados:

- **Service A (Usuarios)**: Gestión de usuarios
- **Service B (Pedidos)**: Gestión de pedidos
- **Service C (Pagos)**: Procesamiento de pagos

## Componentes

- **Kubernetes**: Orquestación de contenedores
- **Docker Compose**: Ejecución local
- **Chaos Engineering**: Pruebas de resiliencia
- **Monitoring**: Prometheus y Grafana
- **CI/CD**: Integración continua con GitHub Actions y Jenkins

## Requisitos

- Docker y Docker Compose (v20.10+)
- Kubernetes (kubectl, minikube o similar)
- Python 3.9+ (solo para desarrollo local sin Docker)
- Node.js 18+ (solo para desarrollo local sin Docker)
- Git

### Instalación de Docker

**Windows 10/11:**

- Descargar [Docker Desktop](https://www.docker.com/products/docker-desktop)
- Ejecutar el instalador
- Reiniciar la computadora
- Verificar: `docker --version` y `docker compose version`

**Linux (Ubuntu/Debian):**

```bash
sudo apt-get update
sudo apt-get install docker.io docker-compose
sudo usermod -aG docker $USER
```

**macOS:**

- Descargar [Docker Desktop para Mac](https://www.docker.com/products/docker-desktop)

## Ejecución Local

### Opción 1: Con Script de Setup (Recomendado)

```bash
cd microservicios-demo
./scripts/setup.sh
```

Este script:

- Crea archivo `.env` desde `.env.example`
- Construye las imágenes Docker
- Inicia todos los servicios
- Verifica que los servicios estén saludables

### Opción 2: Comando Manual

```bash
cd microservicios-demo
docker compose up -d
```

### Verificar Estado de Servicios

```bash
docker compose ps
docker compose logs -f
```

O usar el script de logs:

```bash
./scripts/logs.sh service-a        # Logs de Service A
./scripts/logs.sh all             # Todos los logs
```

### Acceso a Servicios

Una vez que los servicios estén corriendo:

- **Service A (Usuarios)**: http://localhost:5000
  - `GET /health` - Verificar salud
  - `GET /usuarios` - Listar usuarios
  - `POST /usuarios` - Crear usuario
- **Service B (Pedidos)**: http://localhost:8000
  - `GET /health` - Verificar salud
  - `GET /pedidos` - Listar pedidos
  - `POST /pedidos` - Crear pedido
- **Service C (Pagos)**: http://localhost:3000
  - `GET /health` - Verificar salud
  - `GET /pagos` - Listar pagos
  - `POST /pagos` - Crear pago
- **Grafana (Monitoring)**: http://localhost:3001
  - Usuario: `admin`
  - Contraseña: `admin`
- **Prometheus (Métricas)**: http://localhost:9090

### Detener Servicios

```bash
# Parar los servicios pero mantener los volúmenes
docker compose down

# Parar y eliminar todo (incluyendo datos)
docker compose down -v

# O usar el script de cleanup
./scripts/cleanup.sh
```

## Ejecución en Kubernetes

```bash
kubectl apply -f k8s/
```

## Pruebas de Chaos

```bash
./scripts/chaos-test.sh
```

## Documentación

Ver PRESENTACION.md para más detalles
