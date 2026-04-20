"""
ARQUITECTURA Y DISEÑO DEL SISTEMA

Este documento explica la arquitectura técnica del Monitor de Servicio.
"""

# ============================================================================
# INDICE
# ============================================================================

"""
1. Resumen Ejecutivo
2. Componentes del Sistema
3. Flujos de Datos
4. Patrones de Diseño
5. Modelo de Tolerancia a Fallas
6. Diagrama de Estados
7. Secuencia de Eventos
8. Estrategia de Reintentos
9. Manejo de Señales
10. Consideraciones de Rendimiento
"""

# ============================================================================
# 1. RESUMEN EJECUTIVO
# ============================================================================

"""
El Monitor de Servicio implementa un patrón de SUPERVISOR DE PROCESOS.

OBJETIVO PRINCIPAL:
  Supervisar un servicio que puede fallar y reiniciarlo automáticamente
  sin intervención humana.

COMPONENTES CLAVE:
  • Monitor    → Proceso supervisor (padre)
  • Servicio   → Proceso supervisado (hijo)
  • Logger     → Sistema de logging centralizado
  • Config     → Parámetros configurables

PRINCIPIOS:
  ✓ Tolerancia a fallas (detección + recuperación)
  ✓ Auto-recuperación (self-healing)
  ✓ Limitación de reintentos (evitar bucles infinitos)
  ✓ Logging persistente (auditoría y diagnóstico)
  ✓ Terminación ordenada (manejo de señales)
"""

# ============================================================================
# 2. COMPONENTES DEL SISTEMA
# ============================================================================

"""
┌─────────────────────────────────────────────────────────────────────┐
│                        MONITOR DE SERVICIO                          │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │ MONITOR (Process A) - PID: 1000                             │  │
│  │ ────────────────────────────────────────────────────────────│  │
│  │  • Inicia el servicio (subprocess)                          │  │
│  │  • Verifica estado cada N segundos                          │  │
│  │  • Reinicia si detecta fallo                                │  │
│  │  • Limita reintentos (evita loops)                          │  │
│  │  • Termina ordenadamente                                    │  │
│  │  • Registra eventos en logs                                 │  │
│  └──────────────────────────────────────────────────────────────┘  │
│        ▲                                                             │
│        │ subprocess.Popen()                                         │
│        │ poll() cada 3s                                             │
│        ▼                                                             │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │ SERVICIO (Process B) - PID: 1001 (creado dinámicamente)    │  │
│  │ ────────────────────────────────────────────────────────────│  │
│  │  • Ejecuta tareas continuamente                             │  │
│  │  • Puede fallar (5% probabilidad simulada)                  │  │
│  │  • Maneja SIGINT/SIGTERM                                    │  │
│  │  • Registra su actividad en logs                            │  │
│  │  • Se reinicia cuando falla                                 │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                      │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │ LOGGER - Sistema Centralizado de Logging                    │  │
│  │ ────────────────────────────────────────────────────────────│  │
│  │  • Salida a archivo: logs/monitor_*.log                     │  │
│  │  • Salida a consola: INFO+                                  │  │
│  │  • Timestamps automáticos                                   │  │
│  │  • Niveles: DEBUG, INFO, WARNING, ERROR, CRITICAL           │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                      │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │ CONFIG - Parámetros Configurables                           │  │
│  │ ────────────────────────────────────────────────────────────│  │
│  │  • INTERVALO_VERIFICACION = 3s                              │  │
│  │  • LIMITE_REINTENTOS = 10                                   │  │
│  │  • TIEMPO_ESPERA_REINICIO = 5s                              │  │
│  │  • PROBABILIDAD_FALLO = 0.05 (5%)                           │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                      │
└─────────────────────────────────────────────────────────────────────┘
"""

# ============================================================================
# 3. FLUJOS DE DATOS
# ============================================================================

"""
FLUJO PRINCIPAL (Monitor -> Servicio):
───────────────────────────────────────

1. INICIALIZACIÓN
   Monitor                           Servicio
   └─ Carga config
   └─ Configura logger
   └─ subprocess.Popen()  ─────────► Inicia
                                     └─ Configura logger
                                     └─ Registra manejadores
                                     └─ Inicia bucle

2. OPERACIÓN NORMAL
   Monitor                           Servicio
   └─ poll() = None                 └─ Ejecuta tarea cada 2s
   └─ process vivo? ✓               └─ Registra iteración
   └─ Espera 3s                     └─ Continúa ejecutando
   
3. DETECCIÓN DE FALLO
   Monitor                           Servicio
   └─ poll() != None                └─ Excepción no controlada
   └─ Fallo detectado! ◄────────────└─ Proceso termina
   └─ Registra evento
   
4. REINTENTOS
   Monitor                           Servicio
   └─ ¿Excedió límite?              (Terminado)
   ├─ Si: STOP (intervención manual requerida)
   └─ No: Espera 5s
      └─ subprocess.Popen()  ─────► Nuevo proceso
                                     └─ Reinicia desde cero

5. TERMINACIÓN (Ctrl+C)
   Monitor                           Servicio
   └─ SIGINT recibido
   └─ terminate()  ────────────────► Recibe SIGTERM
   └─ wait(timeout=3)               └─ Finaliza ordenadamente
                                     └─ Cierra recursos
                                     └─ Termina proceso


FLUJO DE LOGGING:
─────────────────

Monitor ─┬─► Logger (archivo) ─► logs/monitor_20260420_143022.log
         └─► Logger (consola) ─► Terminal stdout

Servicio ─┬─► Logger (archivo) ─► logs/servicio_20260420_143022.log
          └─► Logger (consola) ─► Terminal stdout

Nota: Cada ejecución crea archivos nuevos con timestamp


FLUJO DE CONFIGURACIÓN:
───────────────────────

config.py ─► monitor.py
         ├─ INTERVALO_VERIFICACION
         ├─ LIMITE_REINTENTOS
         ├─ TIEMPO_ESPERA_REINICIO
         └─ TIEMPO_VENTANA_REINICIO

config.py ─► servicio.py
         ├─ SERVICIO_INTERVALO_TAREA
         ├─ SERVICIO_PROBABILIDAD_FALLO
         └─ SERVICIO_ERRORES_SIMULADOS
"""

# ============================================================================
# 4. PATRONES DE DISEÑO
# ============================================================================

"""
PATRÓN 1: SUPERVISOR DE PROCESOS
─────────────────────────────────

Estructura:
  Padre (Monitor)
    └── Hijo 1 (Servicio) [puede ser reemplazado]
    └── Hijo 2 (Servicio reiniciado)
    └── Hijo N (Servicio reiniciado N veces)

Responsabilidad:
  • Crear procesos hijo
  • Monitorear su estado
  • Reiniciar si es necesario
  • Terminar ordenadamente

Ejemplos reales: systemd, supervisord, PM2, Docker


PATRÓN 2: TOLERANCIA A FALLAS (RESILIENCE PATTERN)
───────────────────────────────────────────────────

Capas:

  CAPA 1: DETECCIÓN
  ┌─────────────────────────────┐
  │ Verificar estado del proceso│
  │ cada 3 segundos             │
  └──────────┬──────────────────┘
             │
  ┌──────────▼──────────────────┐
  │ ¿Proceso vivo?              │
  └──────────┬──────────────────┘
             │
      SÍ◄────┴─────►NO
      
  ┌──────────────────┐  ┌──────────────────┐
  │ CAPA 2: REACCIÓN │  │  FALLO DETECTADO │
  │ Registrar evento │  │ ¿Límite excedido?│
  │ y esperar        │  └─────┬────────┬───┘
  └──────────────────┘        │        │
                             SÍ       NO
                              │        │
                         ┌────▼──┐ ┌──▼─────┐
                         │ STOP  │ │REINICIA│
                         └───────┘ └────┬───┘
                                        │
                         ┌──────────────▼┐
                         │ Esperar 5s    │
                         │ Nuevo proceso │
                         └───────────────┘


PATRÓN 3: LOGGING PERSISTENTE
──────────────────────────────

Propósito: Auditoría y debugging

Niveles de log:
  DEBUG     → Información detallada (desarrollo)
  INFO      → Eventos importantes (usuario)
  WARNING   → Situaciones anómalas (admin)
  ERROR     → Fallos (sysadmin)
  CRITICAL  → Situaciones críticas (emergencia)

Salida múltiple:
  • Archivo:  Persistente, para auditoría
  • Consola:  Inmediata, para seguimiento


PATRÓN 4: SEPARACIÓN DE RESPONSABILIDADES
──────────────────────────────────────────

Módulo              Responsabilidad
───────────────────────────────────────────────────────
logger.py           Centralizar logging
                    ├─ Crear loggers
                    └─ Formatear mensajes

config.py           Centralizar configuración
                    ├─ Parámetros ajustables
                    ├─ Presets predefinidos
                    └─ Funciones de utilidad

servicio.py         Lógica del servicio
                    ├─ Tareas principales
                    ├─ Manejo de fallos
                    └─ Respuesta a señales

monitor.py          Lógica de supervisión
                    ├─ Iniciar servicio
                    ├─ Monitoreo continuo
                    ├─ Gestión de reintentos
                    └─ Terminación ordenada

main.py             Interfaz con usuario
                    ├─ Argumentos CLI
                    ├─ Delegación de tareas
                    └─ Manejo de errores
"""

# ============================================================================
# 5. MODELO DE TOLERANCIA A FALLAS
# ============================================================================

"""
MODELO GENERAL:
───────────────

┌─────────────────────────────────────────────────────┐
│ DISPONIBILIDAD DEL SISTEMA                          │
├─────────────────────────────────────────────────────┤
│                                                      │
│ SIN MONITOREO:                                       │
│ ├─ Servicio inicia              ─────┐             │
│ ├─ Servicio falla                ◄────┤ STOP       │
│ ├─ Sistema no disponible         ─────┘             │
│ └─ Intervención manual requerida                    │
│    Downtime: ∞ (hasta reparación manual)            │
│                                                      │
│ CON MONITOREO:                                       │
│ ├─ Servicio inicia           ─────┐                │
│ ├─ Servicio falla             ◄───┤ Detectado      │
│ ├─ Monitor reinicia           ─────┘                │
│ ├─ Servicio vuelve a iniciar  ─────┐               │
│ ├─ Servicio falla nuevamente  ◄────┤ Detectado     │
│ ├─ Monitor reinicia           ─────┘               │
│ └─ ...continúa automáticamente                      │
│    Downtime: ~5 segundos (configurable)             │
│                                                      │
└─────────────────────────────────────────────────────┘

MEJORA: 
  Sin monitoreo: Downtime hasta reparación
  Con monitoreo: Downtime < 10 segundos en cada fallo


ESTRATEGIA DE REINTENTOS:
────────────────────────

Contador: reintentos_recientes = [timestamp1, timestamp2, ...]

Regla: if len(reintentos_recientes) >= LIMITE_REINTENTOS:
           stop()  # Prevenir bucle infinito

Ventana de tiempo: 60 segundos

┌──────────────────────────────────────────┐
│ Línea de tiempo de eventos               │
├──────────────────────────────────────────┤
│                                          │
│ 00s  Fallo #1  ✓ Dentro de ventana      │
│      Reinicio → Nueva vent.              │
│                                          │
│ 05s  Fallo #2  ✓ Dentro de ventana      │
│      Reinicio → Nueva vent.              │
│                                          │
│ ...repeticiones...                       │
│                                          │
│ 45s  Fallo #10 ✓ Dentro de ventana      │
│      Reinicio → Nueva vent.              │
│                                          │
│ 50s  Fallo #11 ✗ EXCEDIDO LIMITE        │
│      STOP → Intervención manual          │
│                                          │
│ 60s  Se limpian fallos > 60s             │
│      Contador se resetea                 │
│                                          │
│ 65s  Si hay nuevo fallo → Nuevo ciclo    │
│                                          │
└──────────────────────────────────────────┘


NIVEL DE RECUPERACIÓN:

Nivel 1: Recuperación automática
         └─ Reinicio del servicio
         └─ Ejecutado por el monitor

Nivel 2: Recuperación limitada
         └─ Máximo 10 reintentos en 60s
         └─ Previene bucles infinitos

Nivel 3: Escalación manual
         └─ Si se excede límite de reintentos
         └─ Requiere intervención humana

Nivel 4: Análisis de logs
         └─ Revisar logs para diagnosticar
         └─ Hacer correcciones
         └─ Reiniciar manual
"""

# ============================================================================
# 6. DIAGRAMA DE ESTADOS
# ============================================================================

"""
ESTADOS DEL SISTEMA:
────────────────────

        ┌──────────────┐
        │   INICIANDO  │
        └──────┬───────┘
               │ Carga config
               │ Crea logger
               │
        ┌──────▼───────┐
        │ MONITOR_LISTO│
        └──────┬───────┘
               │ subprocess.Popen(servicio.py)
               │
        ┌──────▼──────────────┐
        │ SERVICIO_INICIANDO  │
        └──────┬───────────────┘
               │ Servicio listo
               │
        ┌──────▼────────────────────────────┐
        │  EN OPERACIÓN NORMAL              │
        │ ┌────────────────────────────┐   │
        │ │ poll() cada 3s             │   │
        │ │ ¿Proceso vivo?             │   │
        │ │    SÍ → Continúa           │   │
        │ │    NO → Fallo detectado    │   │
        │ └────────────────────────────┘   │
        └──────┬─────────────────────────┬─┘
               │                         │
         ┌─────▼──────────┐      ┌──────▼────────┐
         │ FALLO DETECTADO│      │ USUARIO CTRL+C│
         └─────┬──────────┘      └──────┬────────┘
               │                        │
         ┌─────▼──────────────────┐    │
         │¿Excedido límite?       │    │
         └─────┬────────┬─────────┘    │
               │        │              │
              SÍ        NO             │
               │        │              │
         ┌─────▼──┐  ┌──▼──────────┐  │
         │ PARADO │  │ REINICIANDO │  │
         │ CRITICO│  └──┬──────────┘  │
         └────────┘     │              │
                        │ Espera 5s    │
                        │              │
                  ┌─────▼──┐           │
                  │ NUEVO  │           │
                  │PROCESO │           │
                  └─────┬──┘           │
                        │              │
                        └──────┬───────┘
                               │
                        ┌──────▼────────┐
                        │  TERMINANDO   │
                        │ • Mata proceso│
                        │ • Limpia logs │
                        │ • Finaliza    │
                        └──────┬────────┘
                               │
                        ┌──────▼────────┐
                        │  PARADO       │
                        └───────────────┘


TRANSICIONES DE ESTADO:

INICIANDO
   ├─► MONITOR_LISTO (config OK)
   └─► ERROR (config inválida)

MONITOR_LISTO
   ├─► SERVICIO_INICIANDO (fork OK)
   └─► ERROR (no puede fork)

SERVICIO_INICIANDO
   ├─► EN_OPERACION (servicio inicia)
   └─► ERROR (servicio no inicia)

EN_OPERACION
   ├─► FALLO_DETECTADO (poll() != None)
   ├─► USUARIO_STOP (SIGINT/SIGTERM)
   └─► OPERANDO (poll() == None)

FALLO_DETECTADO
   ├─► PARADO_CRITICO (límite excedido)
   └─► REINICIANDO (reintento disponible)

REINICIANDO
   ├─► SERVICIO_INICIANDO (wait complete)
   └─► REINICIANDO (espera)

USUARIO_STOP
   ├─► TERMINANDO (mata proceso)
   └─► PARADO (limpieza complete)

PARADO
   └─► Fin del programa

PARADO_CRITICO
   └─► Fin del programa (intervención manual requerida)
"""

# ============================================================================
# 7. SECUENCIA DE EVENTOS
# ============================================================================

"""
EJEMPLO: Operación normal con un fallo

TIEMPO  EVENTO                          MONITOR     SERVICIO    LOG
────────────────────────────────────────────────────────────────────
 00:00  Inicio                          START
        └─ Carga config               READY
        └─ Crea logger                
 
 00:01  Inicia servicio                FORK        ───────────►
        └─ subprocess.Popen()          WAITING
                                                    INICIO
                                                    REGISTRAR
                                                    TAREA #1
 
 00:02  Servicio OK                    MONITOR                  ✓
        └─ poll() = None               DORMIDO
                                                    TAREA #2
                                                    TAREA #3
 
 00:05  Verificación rutinaria         VERIFICAR               ✓
        ├─ poll() = None               OK
        └─ Siguiente en 3s             DORMIDO
                                                    TAREA #4
                                                    ERROR!
 
 00:08  Fallo detectado                FALLO       ◄─────────
        ├─ Calcula reintento 1         CONTADOR=1  TERMINÓ
        ├─ Registra evento             
        └─ Espera 5s                   ESPERANDO
 
 00:13  Reinicia servicio              FORK        ───────────►
        └─ subprocess.Popen()          WAITING
                                                    INICIO
                                                    REGISTRAR
                                                    TAREA #1
 
 00:14  Servicio OK nuevamente         MONITOR                 ✓
        └─ poll() = None               DORMIDO
                                                    TAREA #2
                                                    TAREA #3
 
 00:25  Usuario presiona Ctrl+C        SIGINT◄──────────────
        ├─ Maneja señal                HANDLER
        ├─ Termina servicio            TERMINATE──►
        ├─ Espera respuesta            WAITING      SIGTERM
        └─ Cierra                      SHUTDOWN     CLEANUP
                                                    TERMINA
                                       
 00:26  Monitor cierra                 EXIT

LOGS GENERADOS:
  • monitor_20260420_000000.log
  • servicio_20260420_000000.log


EJEMPLO: Exceso de reintentos

TIEMPO  EVENTO
────────────────────────────────────────
 00:00  Inicio
 
 00:05  Fallo #1 → Reinicio
 00:10  Fallo #2 → Reinicio
 00:15  Fallo #3 → Reinicio
 ...
 00:50  Fallo #10 → Reinicio
 
 00:55  ¡FALLO #11!
        ├─ Cuenta reintentos en ventana 60s
        ├─ Total = 11 >= LIMITE (10)
        ├─ EXCEDIDO LIMITE
        └─ PARADO (intervención manual requerida)
        
 ...    Sistema esperando intervención
        Usuario debe revisar logs y diagnosticar

        Log mostrará:
        "SE EXCEDIÓ LÍMITE DE REINTENTOS"
        "Máximo permitido: 10 en 60s"
        "Intervención manual requerida"
"""

# ============================================================================
# 8. ESTRATEGIA DE REINTENTOS
# ============================================================================

"""
ALGORITMO DE REINTENTOS:
────────────────────────

def verificar_estado():
    estado_proceso = poll()
    
    if estado_proceso is None:
        # Proceso vivo
        return OK
    else:
        # Proceso muerto
        registrar_fallo()
        
        # Limpiar reintentos antiguos (> 60s)
        limpiar_reintentos_antiguos()
        
        # Verificar límite
        if len(reintentos_recientes) >= LIMITE_REINTENTOS:
            log.critical("LÍMITE EXCEDIDO")
            return STOP
        else:
            # Registrar nuevo reintento
            reintentos_recientes.append(now)
            
            # Esperar y reintentar
            wait(5)
            iniciar_servicio()
            return REINTENTANDO


VENTANA DESLIZANTE:
───────────────────

Operación: Se limpia automáticamente reintentos fuera de la ventana

Escenario 1: Fallos agrupados
┌────────────────────────────────┐
│ Segundo 00:    █ Fallo 1       │
│ Segundo 05:    █ Fallo 2       │
│ Segundo 10:    █ Fallo 3       │
│ ...                             │
│ Segundo 55:    █ Fallo 10      │
│ Segundo 60:    ┌───────────────► Limpieza automática
│ Segundo 65:    █ Fallo 11 OK!  │ (Reinicio contador)
│                                 │
│ Contador = [Fallo 11]           │
│ No excede límite → Continúa OK  │
└────────────────────────────────┘

Escenario 2: Fallos distribuidos
┌────────────────────────────────┐
│ Segundo 00:    █ Fallo 1       │
│ Segundo 10:    █ Fallo 2       │
│ Segundo 20:    █ Fallo 3       │
│ Segundo 30:    █ Fallo 4       │
│ Segundo 40:    █ Fallo 5       │
│ Segundo 50:    █ Fallo 6       │
│ Segundo 60:    ┌───────────────► Limpieza
│ Segundo 65:    █ Fallo 7       │ (Reset parcial)
│ Segundo 75:    █ Fallo 8       │
│ Segundo 85:    █ Fallo 9       │
│ Segundo 95:    █ Fallo 10      │
│ Segundo 105:   █ Fallo 11 STOP │ (Límite excedido)
│                                 │
└────────────────────────────────┘


COMPARACIÓN CON OTRAS ESTRATEGIAS:
──────────────────────────────────

1. SIN LÍMITE (Infinito reintentos)
   Problema: Bucle infinito si servicio defectuoso
   
2. CONTADOR FIJO (N reintentos luego STOP)
   Problema: Muy restrictivo si errores son transitorios
   
3. VENTANA DESLIZANTE (Este sistema)
   Ventaja: Balance entre flexibilidad y seguridad
   ✓ Permite recuperación de fallos transitorios
   ✓ Previene bucles infinitos
   ✓ Se resetea automáticamente después de período sin fallos


CONFIGURACIÓN RECOMENDADA POR ESCENARIO:
─────────────────────────────────────────

DESARROLLO:
  INTERVALO = 1s
  LIMITE = 20
  VENTANA = 60s
  Justificación: Más sensible, muchos reinicios

PRODUCCIÓN:
  INTERVALO = 10s
  LIMITE = 5
  VENTANA = 300s
  Justificación: Menos carga, menos tolerancia

TESTING:
  INTERVALO = 2s
  LIMITE = 3
  VENTANA = 60s
  Justificación: Fallos rápi, detecta problemas rápido
"""

# ============================================================================
# 9. MANEJO DE SEÑALES
# ============================================================================

"""
SEÑALES DEL SISTEMA:
───────────────────

Señal    Código  Origen              Acción
─────────────────────────────────────────────────────────
SIGINT   2       Usuario (Ctrl+C)    Interrupción interactiva
SIGTERM  15      Sistema/Process     Terminación ordenada
SIGKILL  9       Sistema             Terminación forzada (no trapeable)
SIGHUP   1       Terminal cerrada    Desconexión terminal


MANEJO EN MONITOR:
──────────────────

def manejador_signal(signum, frame):
    if signum == SIGINT:
        log("SIGINT recibido")
    elif signum == SIGTERM:
        log("SIGTERM recibido")
    
    ejecucion_activa = False
    
    if proceso is not None:
        proceso.terminate()  # Envía SIGTERM
        wait(timeout=3)      # Espera 3s
        if aún vivo:
            proceso.kill()   # Envía SIGKILL


FLUJO DE TERMINACIÓN:
────────────────────

Usuario presiona Ctrl+C
        │
        ▼
    SO envía SIGINT
        │
        ▼
Monitor:
  • Configura ejecucion_activa = False
  • proceso.terminate()  ────────► Servicio recibe SIGTERM
  • wait(timeout=3)                 │
        │                           ▼
        │                      Servicio:
        │                       • Finaliza ordenadamente
        │                       • Cierra archivos
        │                       • Termina proceso
        │
        ├─ Si responde antes de 3s ✓
        │   → wait() completa
        │   → Ambos procesos terminan
        │
        └─ Si NO responde en 3s
            → TimeoutExpired
            → proceso.kill()  ────► Terminación forzada
            → Ambos procesos terminan


SINCRONIZACIÓN:
───────────────

Orden de eventos:
  1. Monitor recibe SIGINT
  2. Monitor establece ejecucion_activa = False
  3. Monitor envía SIGTERM a Servicio
  4. Servicio recibe SIGTERM
  5. Servicio ejecuta su manejador
  6. Servicio limpia recursos
  7. Servicio termina
  8. Monitor detecta fin (poll() != None)
  9. Monitor limpia
  10. Monitor termina


PREVENCIÓN DE PROCESOS HUÉRFANOS:
─────────────────────────────────

Antes (sin monitor):
  Usuario termina → Proceso servicio queda huérfano

Con monitor:
  Usuario termina Monitor
        │
        ▼
  Monitor termina Servicio primero
        │
        ▼
  Luego termina Monitor
  
  Resultado: Ningún proceso huérfano ✓
"""

# ============================================================================
# 10. CONSIDERACIONES DE RENDIMIENTO
# ============================================================================

"""
CONSUMO DE RECURSOS:
───────────────────

Monitor:
  • CPU: ~0.1% (la mayoría del tiempo dormido)
  • Memoria: ~10-15 MB
  • I/O: Mínimo (poll() es muy eficiente)

Servicio:
  • CPU: Depende de la tarea (simulado: bajo)
  • Memoria: ~5-10 MB
  • I/O: Log cada 2s

Sistema Total: ~15-25 MB, <1% CPU (idle)


OPTIMIZACIÓN:
────────────

PARÁMETRO                  IMPACTO
────────────────────────────────────
INTERVALO_VERIFICACION    • Bajo: Más responsivo, más CPU
                          • Alto: Menos CPU, demora en detección

TAMAÑO_LOGS               • Limitar rotación de logs
                          • Archivar periódicamente

NÚMERO_REINTENTOS         • Bajo: Menos ciclos, más rápido fallo
                          • Alto: Más tolerancia, más ciclos

TIEMPO_ESPERA_REINICIO    • Corto: Recuperación rápida, riesgo loop
                          • Largo: Seguro, demora recuperación


ESCALABILIDAD:
──────────────

Monitoreo de 1 servicio:     ✓ Óptimo
Monitoreo de N servicios:    ? Requiere refactoring

Solución para N servicios:
  • Opción 1: N instancias del monitor (independiente)
  • Opción 2: Refactorizar monitor para múltiples servicios
  • Opción 3: Usar supervisor predefinido (systemd, PM2)


BENCHMARKS (Simulado):
──────────────────────

Operación                  Tiempo típico
────────────────────────────────────────
Iniciar Monitor            ~100ms
Iniciar Servicio           ~200ms
Detección de fallo         3-5s (intervalo + detección)
Reinicio completo          ~5.2s (espera + inicio)
Finalización ordenada      ~1-2s

Latencia total fallo→recuperación: ~8-10s
"""

# ============================================================================
# FIN DE ARQUITECTURA Y DISEÑO
# ============================================================================

print("""
Documento de Arquitectura y Diseño
Monitor de Servicio con Tolerancia a Fallas

Secciones disponibles en este archivo:
  1. Resumen Ejecutivo
  2. Componentes del Sistema
  3. Flujos de Datos
  4. Patrones de Diseño
  5. Modelo de Tolerancia a Fallas
  6. Diagrama de Estados
  7. Secuencia de Eventos
  8. Estrategia de Reintentos
  9. Manejo de Señales
  10. Consideraciones de Rendimiento

Todos los contenidos están documentados como comentarios en este archivo.
Revise cada sección para entender la arquitectura completa.

Para información de uso, consulte README.md y QUICKSTART.py
""")
