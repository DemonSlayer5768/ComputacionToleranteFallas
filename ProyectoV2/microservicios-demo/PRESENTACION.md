# Presentación - Computación Tolerante a Fallos

## Objetivo del Proyecto

Demostrar arquitectura de microservicios resiliente capaz de mantener operaciones incluso ante fallos parciales del sistema.

## Arquitectura

### Servicios

1. **Service A - Usuarios (Python/Flask)**
   - Base de datos: PostgreSQL
   - Puerto: 5000

2. **Service B - Pedidos (Python/FastAPI)**
   - Base de datos: MongoDB
   - Puerto: 8000

3. **Service C - Pagos (Node.js/Express)**
   - Base de datos: Redis
   - Puerto: 3000

## Características de Tolerancia a Fallos

- **Replicación de Pods**: Múltiples instancias de cada servicio
- **Health Checks**: Probes de liveness y readiness
- **Rollback Automático**: En caso de fallo en deployments
- **Circuit Breaker**: Prevenir cascadas de fallos
- **Reintentos**: Con backoff exponencial

## Pruebas Implementadas

### Chaos Engineering

- Inyección de fallos de red
- Terminación aleatoria de pods
- Degradación de latencia

### Monitoreo

- Prometheus para métricas
- Grafana para visualización
- Alertas en tiempo real

## Resultados Esperados

- Sistema mantiene funcionalidad con hasta 50% de degradación
- Recuperación automática en < 2 minutos
- Cero pérdida de datos críticos
