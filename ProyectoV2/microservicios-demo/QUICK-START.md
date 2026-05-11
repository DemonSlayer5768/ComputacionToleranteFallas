# Quick Start - Inicio Rápido

## 1. Verificar requisitos

```powershell
# Verificar Docker
docker --version
# Output: Docker version 20.10.x o superior

# Verificar Docker Compose
docker compose version
# Output: Docker Compose version 2.x.x o superior
```

Si Docker no está instalado:

- **Windows/Mac**: Descargar [Docker Desktop](https://www.docker.com/products/docker-desktop)
- **Linux**: Instalar con `sudo apt-get install docker.io docker-compose`

## 2. Iniciar los servicios

```powershell
# Navegar al directorio
cd microservicios-demo

# Opción A: Con script de setup (recomendado)
./scripts/setup.sh

# Opción B: Comando manual
docker compose up -d
```

## 3. Verificar que todo está funcionando

```powershell
# Ver estado de los contenedores
docker compose ps

# Debe mostrar algo como:
# NAME                     COMMAND                  STATUS
# service-a                python app.py            Up 2 minutes
# service-b                uvicorn main:app         Up 2 minutes
# service-c                node index.js            Up 2 minutes
# db-a                     postgres                 Up 2 minutes
# db-b                     mongod                   Up 2 minutes
# db-c                     redis-server             Up 2 minutes
# prometheus               /bin/prometheus          Up 2 minutes
# grafana                  /run.sh                  Up 2 minutes
```

## 4. Acceder a los servicios

Abrir en el navegador:

| Servicio             | URL                          | Notas                                 |
| -------------------- | ---------------------------- | ------------------------------------- |
| Service A (Usuarios) | http://localhost:5000/health | Verificar que responda                |
| Service B (Pedidos)  | http://localhost:8000/health | Verificar que responda                |
| Service C (Pagos)    | http://localhost:3000/health | Verificar que responda                |
| Grafana              | http://localhost:3001        | Usuario: `admin`, Contraseña: `admin` |
| Prometheus           | http://localhost:9090        | Métricas                              |

## 5. Probar los servicios

```bash
# Service A - Crear usuario
curl -X POST http://localhost:5000/usuarios \
  -H "Content-Type: application/json" \
  -d '{"nombre":"Juan"}'

# Service B - Crear pedido
curl -X POST http://localhost:8000/pedidos \
  -H "Content-Type: application/json" \
  -d '{"usuario_id":1}'

# Service C - Crear pago
curl -X POST http://localhost:3000/pagos \
  -H "Content-Type: application/json" \
  -d '{"monto":100.50}'
```

## 6. Ver logs

```powershell
# Ver todos los logs
docker compose logs -f

# Ver logs de un servicio específico
docker compose logs -f service-a
docker compose logs -f service-b
docker compose logs -f service-c
```

## 7. Detener los servicios

```powershell
# Parar sin eliminar datos
docker compose down

# Parar y eliminar todo
docker compose down -v

# O usar el script
./scripts/cleanup.sh
```

## Próximos Pasos

- Ver [README.md](README.md) para documentación completa
- Ver [TROUBLESHOOTING.md](TROUBLESHOOTING.md) si hay problemas
- Revisar [PRESENTACION.md](PRESENTACION.md) para entender la arquitectura
- Explorar los directorios:
  - `service-a-usuarios/` - Código del servicio A
  - `service-b-pedidos/` - Código del servicio B
  - `service-c-pagos/` - Código del servicio C
  - `k8s/` - Configuración de Kubernetes
  - `chaos/` - Experimentos de chaos engineering
  - `monitoring/` - Configuración de monitoreo

## Tips

- Use `docker compose ps` para ver el estado en cualquier momento
- Use `docker compose logs service-a` para debuggear un servicio específico
- Los datos persisten en volúmenes de Docker
- Cambiar puertos en `docker-compose.yml` si hay conflictos
- Ver `TROUBLESHOOTING.md` para solucionar problemas comunes
