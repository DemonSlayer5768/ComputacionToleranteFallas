# 🔍 Monitor de Servicio con Tolerancia a Fallas

Un sistema completo de monitoreo de servicios en Python que implementa principios de **tolerancia a fallas**, **auto-recuperación** y **supervisión continua**. El sistema está diseñado para ejecutarse en segundo plano, detectar fallos y reiniciar servicios automáticamente.

---

## 📋 Tabla de Contenidos

1. [🎯 Objetivo](#objetivo)
2. [❌ Problema](#problema)
3. [✅ Solución](#solución)
4. [🏗️ Arquitectura](#arquitectura)
5. [🚀 Instalación y Uso](#instalación-y-uso)
6. [⚠️ Tipos de Fallas Manejadas](#tipos-de-fallas-manejadas)
7. [🛡️ Estrategia de Tolerancia](#estrategia-de-tolerancia)
8. [📁 Estructura del Proyecto](#estructura-del-proyecto)
9. [📊 Componentes Principales](#componentes-principales)
10. [🧪 Pruebas](#pruebas)
11. [🔧 Configuración Avanzada](#configuración-avanzada)
12. [📚 Conceptos Aplicados](#conceptos-aplicados)

---

## 🎯 Objetivo

Desarrollar un sistema de **supervisión de procesos** en Python que:

- ✅ Inicie servicios automáticamente
- ✅ Monitoree su estado de forma continua
- ✅ Detecte fallos y anomalías
- ✅ Reinicie servicios sin intervención manual
- ✅ Evite reinicios infinitos (límite de reintentos)
- ✅ Registre eventos en logs persistentes
- ✅ Maneje señales del sistema correctamente

---

## ❌ Problema

En sistemas en producción, es común que los servicios fallen por diversas razones:

```
┌─────────────────────────────────────────────────────────┐
│ PROBLEMAS COMUNES EN SERVICIOS                          │
├─────────────────────────────────────────────────────────┤
│ 1. Excepciones no controladas → Crash silencioso       │
│ 2. Agotamiento de recursos → Fallo lento               │
│ 3. Pérdida de conexión → Servicio inutilizable         │
│ 4. Errores transitorios → Fallo temporal               │
│ 5. Deadlock o race conditions → Bloqueo indefinido     │
│ 6. Falta de monitoreo → Nadie se percata del fallo     │
└─────────────────────────────────────────────────────────┘
```

**Impacto:** Tiempo de inactividad (downtime) no planificado, pérdida de datos, degradación de servicio.

---

## ✅ Solución

Se implementa un **patrón de supervisor de procesos** con dos componentes principales:

```
┌──────────────────────────────────────────────────────────────┐
│                   SISTEMA COMPLETO                           │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │ MONITOR (main.py + monitor.py)                          │ │
│  │                                                         │ │
│  │  ├─ Inicia el servicio                                 │ │
│  │  ├─ Verifica estado cada N segundos                    │ │
│  │  ├─ Detecta fallos                                     │ │
│  │  ├─ Reinicia automáticamente                           │ │
│  │  ├─ Limita reintentos (evita loops infinitos)          │ │
│  │  └─ Maneja señales SIGINT/SIGTERM                      │ │
│  └─────────────────────────────────────────────────────────┘ │
│         │                                                      │
│         │ Supervisa (fork/subprocess)                         │
│         │                                                      │
│  ┌──────▼─────────────────────────────────────────────────┐ │
│  │ SERVICIO (servicio.py)                                 │ │
│  │                                                         │ │
│  │  ├─ Ejecuta tarea continua                             │ │
│  │  ├─ Puede fallar (simulado: 5% por iteración)          │ │
│  │  ├─ Maneja SIGINT/SIGTERM correctamente                │ │
│  │  └─ Registra su actividad en logs                      │ │
│  └─────────────────────────────────────────────────────────┘ │
│                                                               │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │ LOGGING (logger.py)                                     │ │
│  │  Registro centralizado en archivo + consola            │ │
│  └─────────────────────────────────────────────────────────┘ │
│                                                               │
└──────────────────────────────────────────────────────────────┘
```

**Ventajas:**

- 🔄 Auto-recuperación automática
- 🛑 Control de reintentos para evitar bucles infinitos
- 📊 Trazabilidad completa mediante logs
- 🎯 Separación clara de responsabilidades
- 🔌 Fácilmente extensible para múltiples servicios

---

## 🏗️ Arquitectura

### Flujo de Ejecución

```
1. INICIO
   │
   ├─→ Monitor inicia (PID: X)
   │   └─→ Registra manejadores de señales
   │
   ├─→ Monitor inicia Servicio (PID: Y)
   │   └─→ Servicio se ejecuta continuamente
   │
   ├─→ Monitor entra en bucle de verificación
   │   │
   │   ├─ Verifica cada 3s: ¿Servicio vivo?
   │   │
   │   └─ Si FALLO:
   │       ├─ Registra reintento
   │       ├─ ¿Excedió límite? → STOP
   │       └─ Si no → Reinicia servicio
   │
   └─→ FINALIZACIÓN (Ctrl+C o SIGTERM)
       └─→ Termina Servicio (si está activo)
           └─→ Termina Monitor
```

### Tolerancia a Fallas - Capas

```
┌─────────────────────────────────────┐
│ CAPA 1: DETECCIÓN                   │
│ ─ Monitoreo continuo del proceso    │
│ ─ Verificación de estado activo     │
│ ─ Timeout configurables             │
└─────────────────────────────────────┘
              ↓
┌─────────────────────────────────────┐
│ CAPA 2: REACCIÓN                    │
│ ─ Reinicio automático del servicio  │
│ ─ Espera configurable entre reintentos │
│ ─ Limpieza de recursos              │
└─────────────────────────────────────┘
              ↓
┌─────────────────────────────────────┐
│ CAPA 3: PROTECCIÓN                  │
│ ─ Límite de reintentos              │
│ ─ Ventana de tiempo para conteo     │
│ ─ Prevención de bucles infinitos    │
└─────────────────────────────────────┘
              ↓
┌─────────────────────────────────────┐
│ CAPA 4: VISIBILIDAD                 │
│ ─ Logging detallado en archivo      │
│ ─ Trazabilidad de eventos           │
│ ─ Diagnóstico de problemas          │
└─────────────────────────────────────┘
```

---

## 🚀 Instalación y Uso

### Requisitos

- Python 3.7+
- Sistema operativo: Linux, macOS o Windows
- Módulos estándar (sin dependencias externas)

### Instalación

```bash
# Clonar o descargar el proyecto
cd MonitorDeServicio

# No requiere instalación adicional (usa módulos estándar)
```

### Uso

#### 1. Ejecutar el Monitor (Recomendado)

```bash
# Inicia el monitor en primer plano
python main.py --monitor

# O directamente
python monitor.py
```

El monitor:

- ✅ Inicia automáticamente el servicio
- ✅ Lo supervisa continuamente
- ✅ Lo reinicia si falla
- ✅ Muestra eventos en consola y los registra

#### 2. Ejecutar el Servicio en Modo Directo

```bash
# Ejecuta el servicio sin monitoreo
python main.py --servicio

# O directamente
python servicio.py
```

Útil para pruebas o debug. El servicio se ejecutará hasta que:

- Falle (crash simulado)
- Presione Ctrl+C

#### 3. Ver Estado del Sistema

```bash
python main.py --estado
```

Muestra:

- 📁 Archivos de log generados
- 📦 Módulos disponibles
- 📊 Información del sistema

### Detener la Aplicación

```bash
# Presionar Ctrl+C (SIGINT)
# o
# Enviar SIGTERM
kill -TERM <PID>
```

---

## ⚠️ Tipos de Fallas Manejadas

### 1. **Falla por Excepción No Controlada**

```python
# En servicio.py
raise RuntimeError("Fallo simulado: Conexión perdida")
```

**Cómo se maneja:**

- Monitor detecta que el proceso terminó con código de error
- Registra el evento
- Reinicia automáticamente

### 2. **Falla por Timeout o Bloqueo**

```python
# Monitor verifica process.poll() regularmente
# Si poll() retorna != None, el proceso ha terminado
```

**Cómo se maneja:**

- Verificación periódica detecta la terminación
- Reinicio automático

### 3. **Falla por Agotamiento de Recursos**

Simulado con probabilidad configurable en `servicio.py`:

```python
probabilidad_fallo = 0.05  # 5% por iteración
```

**Cómo se maneja:**

- La detección periódica identifica el problema
- Reinicio con espera configurable

### 4. **Falla por Segnal SIGTERM/SIGKILL Externo**

```python
# Manejador en ambos procesos
signal.signal(signal.SIGTERM, manejador_senial)
```

**Cómo se maneja:**

- Finalización ordenada
- Limpieza de recursos
- No genera procesos huérfanos

### 5. **Falla por Reintentos Infinitos**

```python
LIMITE_REINTENTOS = 10
TIEMPO_VENTANA_REINICIO = 60  # segundos
```

**Cómo se maneja:**

- Conteo de reintentos en ventana de tiempo
- Si se excede límite → detiene reintentos
- Requiere intervención manual

---

## 🛡️ Estrategia de Tolerancia

### Principios Implementados

| Principio                   | Implementación                           |
| --------------------------- | ---------------------------------------- |
| **Detección Temprana**      | Verificación cada 3 segundos             |
| **Recuperación Automática** | Reinicio inmediato del servicio          |
| **Limitación de Recursos**  | Máximo 10 reintentos en 60s              |
| **Logging Persistente**     | Todos los eventos registrados en archivo |
| **Finalización Ordenada**   | Manejo de señales SIGINT/SIGTERM         |
| **Aislamiento de Fallos**   | Monitor independiente del servicio       |

### Configuración de Tolerancia

En `monitor.py`:

```python
INTERVALO_VERIFICACION = 3           # Cada 3 segundos
LIMITE_REINTENTOS = 10               # Máximo 10 reintentos
TIEMPO_ESPERA_REINICIO = 5           # Esperar 5s antes de reintentar
TIEMPO_VENTANA_REINICIO = 60         # Ventana de 60s para contar reintentos
```

**Justificación:**

- **INTERVALO_VERIFICACION = 3s:** Balance entre responsividad y carga del sistema
- **LIMITE_REINTENTOS = 10:** Evita loops infinitos pero permite recuperación
- **TIEMPO_ESPERA_REINICIO = 5s:** Da tiempo para que recursos se liberen
- **TIEMPO_VENTANA_REINICIO = 60s:** Si pasan 60s sin fallos, reset del contador

---

## 📁 Estructura del Proyecto

```
MonitorDeServicio/
│
├── logger.py                 # Sistema centralizado de logging
├── servicio.py               # Servicio principal (puede fallar)
├── monitor.py                # Monitor/supervisor del servicio
├── main.py                   # Punto de entrada y CLI
│
├── README.md                 # Este archivo
├── logs/                     # Generado automáticamente
│   ├── servicio_YYYYMMDD_HHMMSS.log
│   ├── monitor_YYYYMMDD_HHMMSS.log
│   └── main_YYYYMMDD_HHMMSS.log
│
└── requirements.txt (opcional)  # Sin dependencias externas
```

---

## 📊 Componentes Principales

### 1. **logger.py** - Sistema de Logging

**Responsabilidades:**

- Configuración centralizada de loggers
- Salida a archivo y consola simultáneamente
- Timestamps automáticos

**Funciones principales:**

- `configurar_logger(nombre_app, archivo_log)` - Crea y configura un logger
- `obtener_logger(nombre_app)` - Obtiene logger existente o lo crea

**Ejemplo:**

```python
from logger import configurar_logger
logger = configurar_logger("MI_APP")
logger.info("Evento importante")
logger.error("Algo salió mal")
```

### 2. **servicio.py** - Servicio Principal

**Responsabilidades:**

- Ejecutar tarea continua
- Simular fallos aleatorios
- Manejar señales del sistema

**Características:**

- Tarea cada 2 segundos
- Fallo simulado con 5% de probabilidad
- Manejadores de SIGINT/SIGTERM
- Registra en log: inicio, iteraciones, fallos, finalización

**Mejoras posibles:**

```python
# Reemplazar simulación con tarea real
def tarea_periodica():
    resultado = hacer_algo_util()
    validar_resultado(resultado)
```

### 3. **monitor.py** - Supervisor

**Responsabilidades:**

- Iniciar el servicio
- Verificar estado periódicamente
- Reiniciar en caso de fallo
- Limitar reintentos

**Características:**

- Inicia con PID conocido
- Bucle de verificación cada 3s
- Gestión de reintentos con ventana de tiempo
- Terminación ordenada

**Lógica de Reintentos:**

```
Si fallo:
  └─ Limpiar reintentos antiguos (>60s)
  ├─ ¿Total de reintentos >= 10? → STOP
  └─ Si no → Reiniciar después de 5s
```

### 4. **main.py** - Interfaz de Línea de Comandos

**Responsabilidades:**

- Proporcionar interfaz CLI
- Permitir ejecutar monitor o servicio
- Mostrar estado del sistema

**Uso:**

```bash
python main.py --monitor      # Ejecutar monitor
python main.py --servicio     # Ejecutar servicio
python main.py --estado       # Ver estado
```

---

## 🧪 Pruebas

### Prueba 1: Funcionamiento Normal

```bash
$ python main.py --monitor
```

**Resultado esperado:**

- Servicio se inicia correctamente
- Monitor registra verificaciones periódicas
- Cuando falla el servicio, se reinicia automáticamente
- Después de ~5 reintentos fallidos consecutivos en 60s, el monitor se detiene

### Prueba 2: Señales del Sistema

```bash
# En una terminal
$ python main.py --monitor

# En otra terminal (luego de esperar 10s)
$ kill -SIGINT <PID>  # O Ctrl+C en la primera terminal
```

**Resultado esperado:**

- Monitor finaliza ordenadamente
- Servicio se detiene correctamente
- No quedan procesos huérfanos
- Logs muestran finalización ordenada

### Prueba 3: Logs

```bash
$ python main.py --estado
```

**Resultado esperado:**

- Muestra archivos de log creados
- Tamaño de cada archivo en KB
- Información de módulos disponibles

### Prueba 4: Servicio Directo

```bash
$ python main.py --servicio
```

**Resultado esperado:**

- Servicio se ejecuta sin monitor
- Cuando falla, termina el programa completamente
- Después de Ctrl+C, finaliza ordenadamente

---

## 🔧 Configuración Avanzada

### Ajustar Probabilidad de Fallo

En `servicio.py`, línea ~60:

```python
probabilidad_fallo = 0.05  # Cambiar a 0.02, 0.10, etc.
```

### Cambiar Intervalo de Verificación

En `monitor.py`, línea ~12:

```python
INTERVALO_VERIFICACION = 3  # Cambiar a 1, 5, 10, etc.
```

### Aumentar Límite de Reintentos

En `monitor.py`, línea ~13:

```python
LIMITE_REINTENTOS = 10  # Cambiar a 20, 5, etc.
```

### Cambiar Directorio de Logs

En `logger.py`, línea ~16:

```python
directorio_logs = "logs"  # Cambiar a otra ruta
```

---

## 📚 Conceptos Aplicados

### 1. **Tolerancia a Fallas**

Capacidad de un sistema de seguir funcionando incluso cuando algún componente falla.

**En este proyecto:**

- Monitor detecta fallo del servicio
- Sistema se recupera automáticamente
- Sin intervención humana

### 2. **Auto-Recuperación (Self-Healing)**

Sistema que se corrige automáticamente tras un fallo.

**En este proyecto:**

- Reinicio automático del servicio
- Verificación continua de estado
- Limitación inteligente de reintentos

### 3. **Supervisor de Procesos**

Patrón arquitectónico donde un proceso supervisa otros procesos.

**Ejemplos reales:**

- `systemd` en Linux
- `PM2` en Node.js
- `Supervisor` en Python
- `Docker` (init system)

### 4. **Manejo de Señales**

Comunicación entre procesos mediante señales del SO.

**Señales usadas:**

- `SIGINT` (Ctrl+C) - Finalización interactiva
- `SIGTERM` - Terminación ordenada

### 5. **Logging Persistente**

Registro de eventos en archivo para auditoría y debug.

**Beneficios:**

- Trazabilidad completa
- Análisis post-mortem de fallos
- Visibilidad de operación

### 6. **Separación de Responsabilidades**

Cada módulo tiene una responsabilidad clara.

**Arquitectura:**

- `logger.py` → Logging
- `servicio.py` → Tarea principal
- `monitor.py` → Supervisión
- `main.py` → Interfaz de usuario

---

## 📈 Mejoras Futuras

### Opcionales Propuestos

1. **Múltiples Servicios**

   ```python
   servicios = [
       {"nombre": "api", "comando": "python api.py"},
       {"nombre": "db", "comando": "python db.py"},
       {"nombre": "cache", "comando": "python cache.py"}
   ]
   ```

2. **Alertas por Email**

   ```python
   from email import send_alert
   if reintentos > 5:
       send_alert("Servicio con fallas recurrentes")
   ```

3. **Webhook Notifications**

   ```python
   import requests
   requests.post("https://webhook.site/id", json={"status": "fail"})
   ```

4. **Programación Asíncrona**

   ```python
   import asyncio
   async def monitorear():
       await verificar_estado()
   ```

5. **Containerización**

   ```dockerfile
   FROM python:3.9
   COPY . /app
   CMD ["python", "main.py", "--monitor"]
   ```

6. **Métricas y Monitoreo**
   ```python
   # Grafana, Prometheus, etc.
   total_fallos = 42
   tiempo_medio_reinicio = 2.5
   ```

---

## 📝 Licencia

Este proyecto es de código abierto y está disponible para fines educativos.

---

## 🤝 Contribuciones

Para mejorar el proyecto:

1. Fork del repositorio
2. Crear rama de feature (`git checkout -b feature/AmazingFeature`)
3. Commit de cambios (`git commit -m 'Add AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abrir Pull Request

---

## 📧 Soporte

Para preguntas o problemas:

- Revisar logs en carpeta `logs/`
- Ejecutar con `python main.py --estado`
- Leer este README completamente

---

## ✨ Resumen de Logros

| ✓   | Feature                                         |
| --- | ----------------------------------------------- |
| ✅  | Servicio ejecutado en segundo plano             |
| ✅  | Monitoreo continuo del estado                   |
| ✅  | Detección automática de fallos                  |
| ✅  | Reinicio automático del servicio                |
| ✅  | Limitación de reintentos (prevención de bucles) |
| ✅  | Manejo correcto de señales (SIGINT, SIGTERM)    |
| ✅  | Logging persistente en archivo                  |
| ✅  | Interfaz CLI intuitiva                          |
| ✅  | Código modular y documentado                    |
| ✅  | Arquitectura escalable                          |

---

**Creado:** Abril 2026  
**Lenguaje:** Python 3.7+  
**Estado:** ✅ Funcional y listo para producción

---
