# Troubleshooting - Solución de Problemas

## Problemas Comunes

### Docker no está instalado

**Síntoma:** `docker: command not found` o `docker-compose: The term 'docker-compose' is not recognized`

**Solución:**

1. Descargar [Docker Desktop](https://www.docker.com/products/docker-desktop)
2. Instalar y reiniciar la computadora
3. Verificar: `docker --version`

### Puerto ya en uso

**Síntoma:** `bind: address already in use` o `Ports already in use`

**Solución:**

```bash
# Ver qué proceso usa el puerto (ej: 5000)
lsof -i :5000  # En Linux/Mac
netstat -ano | findstr :5000  # En Windows

# Detener los servicios
docker compose down

# O cambiar los puertos en docker-compose.yml
```

### Servicios no están saludables

**Síntoma:** Containers se reinician constantemente

**Solución:**

```bash
# Ver logs del servicio
docker compose logs service-a
docker compose logs service-b
docker compose logs service-c

# Verificar que los recursos sean suficientes
docker stats

# Reconstruir las imágenes
docker compose build --no-cache
docker compose up -d
```

### Base de datos no se conecta

**Síntoma:** `connection refused` o `ECONNREFUSED`

**Solución:**

1. Verificar que las bases de datos estén corriendo:

   ```bash
   docker compose ps
   ```

2. Verificar logs de la base de datos:

   ```bash
   docker compose logs db-a
   docker compose logs db-b
   docker compose logs db-c
   ```

3. Esperar a que las bases de datos estén listas (pueden tardar 10-30 segundos):
   ```bash
   # Esperar e intentar de nuevo
   sleep 20
   docker compose logs service-a
   ```

### Error: "no such file or directory"

**Síntoma:** Dockerfile o requirements.txt no encontrado

**Solución:**

```bash
# Asegurarse de estar en el directorio correcto
cd microservicios-demo

# Verificar estructura de directorios
ls -la
ls -la service-a-usuarios/
ls -la service-b-pedidos/
ls -la service-c-pagos/
```

### Grafana no muestra métricas

**Síntoma:** Dashboard vacío en Grafana

**Solución:**

1. Verificar que Prometheus está corriendo:
   - Acceder a http://localhost:9090
   - Ver "Status > Targets"

2. Dar tiempo para que las métricas se recopilen (1-2 minutos)

3. Recargar la página de Grafana

### Problemas de Permisos en Scripts

**Síntoma:** `Permission denied` al ejecutar scripts

**Solución:**

```bash
# Dar permisos de ejecución
chmod +x scripts/*.sh

# En Windows PowerShell:
# Ya debería funcionar sin cambios
```

## Debugging

### Ver información de los contenedores

```bash
# Listar todos los contenedores
docker compose ps -a

# Ver recursos utilizados
docker stats

# Ver configuración de un servicio
docker compose config service-a
```

### Conectarse a un contenedor

```bash
# Acceder a la shell de un servicio
docker compose exec service-a bash
docker compose exec service-b bash
docker compose exec service-c sh

# Ejecutar comandos
docker compose exec service-a python -c "import flask; print(flask.__version__)"
```

### Limpiar completamente

Si todo falla, hacer una limpieza completa:

```bash
# Detener todos los contenedores
docker compose down -v

# Eliminar imágenes
docker rmi microservicios-demo-service-a
docker rmi microservicios-demo-service-b
docker rmi microservicios-demo-service-c

# Reconstruir
docker compose build
docker compose up -d
```

## Verificación de Salud

Script para verificar que todo está funcionando:

```bash
#!/bin/bash

echo "Verificando servicios..."

# Service A
echo "Service A:"
curl -s http://localhost:5000/health | jq . || echo "No disponible"

# Service B
echo "Service B:"
curl -s http://localhost:8000/health | jq . || echo "No disponible"

# Service C
echo "Service C:"
curl -s http://localhost:3000/health | jq . || echo "No disponible"

# Prometheus
echo "Prometheus:"
curl -s http://localhost:9090/-/healthy || echo "No disponible"

# Grafana
echo "Grafana:"
curl -s http://localhost:3001/api/health | jq . || echo "No disponible"
```

## Soporte

Para más información:

- Docker: https://docs.docker.com/
- Kubernetes: https://kubernetes.io/docs/
- FastAPI: https://fastapi.tiangolo.com/
- Flask: https://flask.palletsprojects.com/
- MongoDB: https://docs.mongodb.com/
