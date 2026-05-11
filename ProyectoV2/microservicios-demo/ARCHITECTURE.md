# Arquitectura Técnica

## Visión General

Sistema de microservicios distribuido diseñado para demostrar principios de tolerancia a fallos, escalabilidad y resiliencia.

```
┌─────────────────────────────────────────────────────────┐
│                     API Gateway / Ingress               │
└────────┬─────────────────┬──────────────────┬───────────┘
         │                 │                  │
    ┌────▼────┐       ┌────▼────┐        ┌────▼────┐
    │Service A │       │Service B │       │Service C │
    │(Usuarios)│       │(Pedidos) │       │(Pagos)  │
    │ Flask    │       │ FastAPI  │       │Express  │
    └────┬────┘       └────┬────┘        └────┬────┘
         │                 │                  │
    ┌────▼────┐       ┌────▼────┐        ┌────▼────┐
    │PostgreSQL│       │ MongoDB  │       │  Redis  │
    │          │       │          │       │         │
    └──────────┘       └──────────┘       └─────────┘

┌──────────────────────────────────────────────────────────┐
│             Monitoring & Observability                   │
│  ┌──────────────┐    ┌──────────────────┐                │
│  │ Prometheus   │───▶│    Grafana       │                │
│  └──────────────┘    └──────────────────┘                │
└──────────────────────────────────────────────────────────┘
```

## Componentes

### Servicios

#### Service A - Gestión de Usuarios

- **Framework**: Flask (Python)
- **Database**: PostgreSQL
- **Puerto**: 5000
- **Endpoints**:
  - `GET /health` - Health check
  - `GET /ready` - Readiness probe
  - `GET /usuarios` - Listar usuarios
  - `POST /usuarios` - Crear usuario
  - `GET /usuarios/{id}` - Obtener usuario

#### Service B - Gestión de Pedidos

- **Framework**: FastAPI (Python)
- **Database**: MongoDB
- **Puerto**: 8000
- **Endpoints**:
  - `GET /health` - Health check
  - `GET /ready` - Readiness probe
  - `GET /pedidos` - Listar pedidos
  - `POST /pedidos` - Crear pedido
  - `GET /pedidos/{id}` - Obtener pedido
  - `PUT /pedidos/{id}` - Actualizar pedido

#### Service C - Procesamiento de Pagos

- **Framework**: Express (Node.js)
- **Database**: Redis
- **Puerto**: 3000
- **Endpoints**:
  - `GET /health` - Health check
  - `GET /ready` - Readiness probe
  - `GET /pagos` - Listar pagos
  - `POST /pagos` - Crear pago
  - `GET /pagos/{id}` - Obtener pago
  - `POST /pagos/{id}/procesar` - Procesar pago

### Infraestructura

#### Docker Compose

- Orquestación local de servicios
- Fácil setup de desarrollo
- Aislamiento de servicios

#### Kubernetes

- Orquestación de producción
- Auto-scaling
- Health checks automáticos
- Rolling updates

#### Prometheus

- Recopilación de métricas
- Time-series database
- 15 días de retención (configurable)

#### Grafana

- Visualización de métricas
- Dashboards personalizables
- Alertas en tiempo real

### Bases de Datos

| Servicio  | BD         | Tipo       | Propósito                       |
| --------- | ---------- | ---------- | ------------------------------- |
| Service A | PostgreSQL | Relacional | Datos estructurados de usuarios |
| Service B | MongoDB    | Document   | Flexible schema para pedidos    |
| Service C | Redis      | Key-Value  | Cache de pagos en tiempo real   |

## Patrones de Tolerancia a Fallos

### 1. Health Checks

```yaml
livenessProbe:
  httpGet:
    path: /health
    port: 5000
  initialDelaySeconds: 10
  periodSeconds: 10

readinessProbe:
  httpGet:
    path: /ready
    port: 5000
  initialDelaySeconds: 5
  periodSeconds: 5
```

### 2. Replicación

Cada servicio tiene 3 réplicas en Kubernetes:

```yaml
spec:
  replicas: 3
```

### 3. Rolling Updates

```yaml
strategy:
  type: RollingUpdate
  rollingUpdate:
    maxSurge: 1
    maxUnavailable: 0
```

### 4. Resource Limits

```yaml
resources:
  requests:
    cpu: 100m
    memory: 128Mi
  limits:
    cpu: 500m
    memory: 512Mi
```

### 5. Circuit Breaker

Implementado en código de los servicios para evitar cascadas de fallos

## Flujos de Datos

### Creación de un Pedido Completo

```
Usuario → Service A (crear usuario)
           ↓
        PostgreSQL
           ↓
Usuario recibe ID
           ↓
Usuario → Service B (crear pedido)
           ↓
        MongoDB
           ↓
Pedido recibe ID
           ↓
Usuario → Service C (procesar pago)
           ↓
        Redis
           ↓
Pago completado
```

## Gestión de Errores

### En Service A (Flask)

- Validación de entrada
- Manejo de excepciones de BD
- Retry automático con backoff

### En Service B (FastAPI)

- HTTP exceptions con códigos apropiados
- Validación con Pydantic
- Logging estructurado

### En Service C (Express)

- Try-catch blocks
- Error middleware
- Reconexión automática a Redis

## Monitoreo

### Métricas Clave

1. **Request Rate** - Solicitudes por segundo
2. **Error Rate** - Errores por segundo
3. **Response Time** - Latencia P50, P95, P99
4. **Pod Restarts** - Reconexiones de pods
5. **Memory Usage** - Uso de memoria por pod
6. **CPU Usage** - Uso de CPU por pod

### Dashboards de Grafana

- Overview: Estado general del sistema
- Services: Métricas por servicio
- Infrastructure: Uso de recursos
- Errors: Tasa de errores y logs

## Seguridad

### Elementos Implementados

- Secrets de Kubernetes para credenciales
- ConfigMaps para configuración no sensible
- Network policies (en K8s)
- RBAC (preparado para implementación)

### A Considerar para Producción

- TLS/SSL para comunicación
- OAuth2/JWT para autenticación
- Vault para gestión de secretos
- Pod Security Policies
- Network Ingress policies

## Escalabilidad

### Horizontal Scaling

- Cada servicio puede escalarse independientemente
- Kubernetes auto-scaling based on CPU/memory
- Load balancing automático entre replicas

### Vertical Scaling

- Aumentar recursos límites en deployment.yaml
- Database read replicas para Service A
- Sharding en MongoDB para Service B

## Performance

### Optimizaciones Implementadas

- Connection pooling en SQLAlchemy
- Async/await en FastAPI
- Redis caching en Service C
- HTTP keep-alive

### Latencia Esperada

- Service A: <100ms
- Service B: <150ms
- Service C: <50ms

## Testing

### Tipos de Tests

1. **Unit Tests** - En carpeta `tests/` de cada servicio
2. **Integration Tests** - Docker Compose para testing
3. **Chaos Tests** - Inyección de fallos con Chaos Mesh
4. **Load Tests** - con Apache Bench o similar

### Ejecución de Tests

```bash
# Unit tests
docker compose exec service-a pytest
docker compose exec service-b pytest
docker compose exec service-c npm test

# Load tests
./scripts/load-test.sh

# Chaos tests
./scripts/chaos-test.sh
```

## Deployment

### Local (Desarrollo)

```bash
docker compose up -d
```

### Kubernetes (Producción)

```bash
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/secrets.yaml
kubectl apply -f k8s/service-a/
kubectl apply -f k8s/service-b/
kubectl apply -f k8s/service-c/
```

### CI/CD

- GitHub Actions para push a main
- Jenkins pipeline disponible
- Automatic testing y deployment

## Roadmap

### Corto Plazo

- [ ] Implementar circuit breakers
- [ ] Agregar distributed tracing (Jaeger)
- [ ] Implementar authentication

### Mediano Plazo

- [ ] Service mesh (Istio)
- [ ] API Gateway (Kong/Nginx Ingress)
- [ ] Event streaming (Kafka)

### Largo Plazo

- [ ] Multi-region deployment
- [ ] Advanced autoscaling policies
- [ ] ML-based anomaly detection
