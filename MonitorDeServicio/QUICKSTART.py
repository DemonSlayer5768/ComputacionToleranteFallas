"""
GUÍA DE INICIO RÁPIDO - Monitor de Servicio

Este archivo proporciona instrucciones paso a paso para empezar.
"""

# ============================================================================
# 1. VERIFICAR REQUISITOS
# ============================================================================

# Asegúrate de tener Python 3.7 o superior:
# $ python --version
# Python 3.9.x o superior

# No se requieren instalaciones adicionales. El proyecto usa solo módulos 
# estándar de Python:
# - subprocess
# - signal
# - time
# - logging
# - os
# - sys
# - argparse
# - random
# - datetime


# ============================================================================
# 2. ESTRUCTURA DEL PROYECTO
# ============================================================================

# Tu carpeta debe contener estos archivos:
# 
# MonitorDeServicio/
# ├── logger.py              ← Sistema de logging
# ├── servicio.py            ← Servicio que se monitorea
# ├── monitor.py             ← Monitor que supervisa
# ├── main.py                ← Punto de entrada (CLI)
# ├── config.py              ← Configuración personalizable
# ├── demo.py                ← Demostración interactiva
# ├── README.md              ← Documentación completa
# ├── requirements.txt       ← Dependencias (solo módulos std)
# └── logs/                  ← Generado automáticamente
#     ├── servicio_*.log
#     ├── monitor_*.log
#     └── ...


# ============================================================================
# 3. EJECUCIÓN RÁPIDA (3 FORMAS)
# ============================================================================

# OPCIÓN A: Línea de comandos simple
# ─────────────────────────────────────
# $ python monitor.py
# 
# Inicia el monitor directamente. Es la forma más simple.
# El servicio se monitorea automáticamente.
#
# Resultado: Monitor + Servicio ejecutándose
# Presione Ctrl+C para detener


# OPCIÓN B: Usando main.py con argumentos
# ─────────────────────────────────────────
# $ python main.py --monitor
#
# Equivalente a "python monitor.py" pero con más opciones
#
# Otros comandos:
# $ python main.py --servicio    # Solo servicio (sin monitoreo)
# $ python main.py --estado      # Ver estado del sistema
# $ python main.py --help        # Ver todas las opciones


# OPCIÓN C: Modo interactivo con demo.py
# ───────────────────────────────────────
# $ python demo.py
#
# Abre un menú interactivo donde puede:
# - Ver una demostración automática
# - Ejecutar el monitor
# - Ejecutar el servicio
# - Ver estado del sistema
# - Ver logs recientes


# ============================================================================
# 4. FLUJO DE EJECUCIÓN TÍPICO
# ============================================================================

# 1. Abra una terminal en la carpeta del proyecto
# 2. Ejecute uno de estos comandos:

# Para principiantes:
#   python demo.py                    # Menú interactivo

# Para usuarios intermedios:
#   python main.py --monitor          # Monitor simple

# Para usuarios avanzados:
#   python monitor.py                 # Más control


# ============================================================================
# 5. QUÉ SUCEDE CUANDO LO EJECUTA
# ============================================================================

# FASE 1: Monitor se inicia
# ├─ Configura manejadores de señales
# ├─ Inicia el Servicio (subprocess)
# └─ Registra el evento en log

# FASE 2: Servicio se ejecuta
# ├─ Ejecuta tareas cada 2 segundos
# ├─ Registra en log cada iteración
# ├─ Ocasionalmente falla (5% probabilidad)
# └─ Cuando falla, genera una excepción

# FASE 3: Monitor detecta el fallo
# ├─ poll() retorna un código de error
# ├─ Registra el evento
# ├─ Verifica si excede límite de reintentos
# └─ Si no excede, reinicia el servicio

# FASE 4: Servicio se reinicia
# ├─ Se inicia de nuevo (nuevo proceso)
# ├─ Monitoreo continúa
# └─ Vuelve a la FASE 2

# FASE 5: Finalización (Ctrl+C)
# ├─ Monitor recibe SIGINT
# ├─ Termina el Servicio correctamente
# └─ Se cierran ambos procesos


# ============================================================================
# 6. INTERPRETAR LOS LOGS
# ============================================================================

# Los logs se generan en la carpeta "logs/"
# Cada ejecución crea archivos nuevos con timestamp
#
# Archivos típicos:
# - monitor_20260420_143022.log     (log del monitor)
# - servicio_20260420_143022.log    (log del servicio)
# - main_20260420_143022.log        (log de main.py)

# SÍMBOLOS EN LOS LOGS:
# 🚀 = Inicio
# ✅ = Operación exitosa
# ⚠️  = Advertencia
# ❌ = Error
# 💥 = Error crítico
# 🔄 = Reintentar
# 🔍 = Monitoreo
# 📍 = Señal recibida

# EJEMPLO DE LOG DEL MONITOR:
# ────────────────────────────
# 2026-04-20 14:30:22 - MONITOR - INFO - 🔍 MONITOR DE SERVICIOS INICIADO
# 2026-04-20 14:30:22 - MONITOR - INFO - 🚀 Iniciando servicio principal...
# 2026-04-20 14:30:22 - MONITOR - INFO - ✓ Servicio iniciado exitosamente - PID: 12345
# 2026-04-20 14:30:25 - MONITOR - INFO - ✅ Monitor funcionando - Ciclo #1...
# 2026-04-20 14:30:35 - MONITOR - ERROR - 💥 FALLO DETECTADO - El servicio ha terminado
# 2026-04-20 14:30:35 - MONITOR - WARNING - 🔄 REINICIANDO SERVICIO en 5s...
# 2026-04-20 14:30:40 - MONITOR - INFO - 🚀 Iniciando servicio principal...


# ============================================================================
# 7. CASOS DE USO COMUNES
# ============================================================================

# CASO 1: Quiero ver si funciona correctamente
# ───────────────────────────────────────────
# $ python demo.py
# (Seleccione opción 1: "Ver demostración completa")
# El sistema se ejecutará durante 30 segundos mostrando todo en la consola

# Resultado esperado:
# ✓ Monitor iniciado
# ✓ Servicio iniciado
# ✓ Iteraciones ejecutándose
# ✓ Ocasionalmente detecta fallos
# ✓ Servicio se reinicia
# ✓ Los logs se registran correctamente


# CASO 2: Quiero ejecutar el monitor indefinidamente
# ──────────────────────────────────────────────────
# $ python main.py --monitor
# 
# El monitor continuará ejecutándose hasta que presione Ctrl+C
# Útil para dejar el servicio funcionando en segundo plano


# CASO 3: Quiero probar el servicio sin monitoreo
# ────────────────────────────────────────────────
# $ python main.py --servicio
# 
# El servicio se ejecuta directamente
# Cuando falle, simplemente termina el programa
# Útil para debug del servicio


# CASO 4: Quiero ver qué ha pasado recientemente
# ──────────────────────────────────────────────
# $ python main.py --estado
# 
# Muestra:
# - Archivos de log más recientes
# - Tamaño de cada archivo
# - Módulos disponibles


# CASO 5: Quiero cambiar la probabilidad de fallo
# ───────────────────────────────────────────────
# Editar "config.py" y cambiar:
# SERVICIO_PROBABILIDAD_FALLO = 0.05  # a 0.20 para 20%
# 
# $ python main.py --monitor
# Ahora los fallos serán más frecuentes


# CASO 6: Quiero usar presets predefinidos
# ────────────────────────────────────────
# La carpeta config.py tiene 3 presets:
# - "desarrollo"    : Sensible a fallos, verificación frecuente
# - "produccion"    : Tolerante, menos verificaciones
# - "testing"       : 50% de fallos para pruebas intensivas
#
# Para usarlos, editar monitor.py o servicio.py para importar:
# from config import obtener_preset
# config = obtener_preset("testing")


# ============================================================================
# 8. SOLUCIÓN DE PROBLEMAS
# ============================================================================

# PROBLEMA: ModuleNotFoundError: No module named 'servicio'
# ──────────────────────────────────────────────────────────
# SOLUCIÓN: Asegúrese de estar en la carpeta correcta:
# $ cd MonitorDeServicio
# $ python main.py --monitor

# PROBLEMA: Permission denied (en Linux/Mac)
# ───────────────────────────────────────────
# SOLUCIÓN: Hacer archivos ejecutables:
# $ chmod +x monitor.py
# $ chmod +x servicio.py

# PROBLEMA: Los logs no se generan
# ──────────────────────────────────
# SOLUCIÓN: La carpeta "logs" se crea automáticamente
# Si no aparece, el sistema no tiene permisos
# Verificar permisos de escritura en la carpeta

# PROBLEMA: El servicio se detiene inmediatamente
# ────────────────────────────────────────────────
# SOLUCIÓN: Ejecute primero en modo directo:
# $ python main.py --servicio
# Revise el log para ver el error exacto

# PROBLEMA: Procesos quedados (zombie processes)
# ───────────────────────────────────────────────
# SOLUCIÓN: Verificar con:
# $ ps aux | grep python        # En Linux/Mac
# $ tasklist | find "python"    # En Windows
#
# Matar el proceso con:
# $ kill -9 <PID>               # En Linux/Mac
# $ taskkill /PID <PID> /F      # En Windows


# ============================================================================
# 9. PERSONALIZACIÓN
# ============================================================================

# Todos los parámetros están en config.py:
#
# MONITOR_INTERVALO_VERIFICACION = 3      # Cambiar a 1, 5, 10...
# MONITOR_LIMITE_REINTENTOS = 10          # Cambiar a 5, 20...
# MONITOR_TIEMPO_ESPERA_REINICIO = 5      # Cambiar a 2, 10...
# SERVICIO_PROBABILIDAD_FALLO = 0.05      # Cambiar a 0.01, 0.20...

# Luego importar en los módulos:
# from config import MONITOR_INTERVALO_VERIFICACION


# ============================================================================
# 10. PRÓXIMOS PASOS
# ============================================================================

# 1. EJECUCIÓN INICIAL:
#    $ python demo.py
#    Seleccione opción 1 para ver demostración

# 2. LECTURA:
#    Abra README.md para entender la arquitectura

# 3. EXPLORACIÓN:
#    Revise los archivos de log en carpeta "logs"

# 4. EXPERIMENTACIÓN:
#    Modifique config.py y observe los cambios

# 5. EXTENSIÓN:
#    Agregue múltiples servicios o notificaciones

# 6. PRODUCCIÓN:
#    Contemple usar systemd, Docker o PM2 para deployments


# ============================================================================
# 11. COMANDOS RÁPIDOS
# ============================================================================

# Ver los logs en tiempo real (Linux/Mac):
# $ tail -f logs/monitor_*.log

# Ver los logs en tiempo real (Windows PowerShell):
# > Get-Content (Get-ChildItem logs/ -Name -Latest 1) -Wait

# Limpiar los logs viejos:
# $ rm -rf logs/*        # Linux/Mac
# > Remove-Item logs\*   # Windows PowerShell

# Contar líneas en los logs:
# $ wc -l logs/*.log     # Linux/Mac
# > (Get-Content logs/*.log).Count  # Windows PowerShell


# ============================================================================
# 12. REFERENCIAS
# ============================================================================

# Documentación oficial de módulos usados:
# - subprocess: https://docs.python.org/3/library/subprocess.html
# - signal: https://docs.python.org/3/library/signal.html
# - logging: https://docs.python.org/3/library/logging.html

# Para más información, lea:
# - README.md      (Documentación completa)
# - config.py      (Parámetros configurables)
# - monitor.py     (Lógica del monitor)
# - servicio.py    (Lógica del servicio)

# ============================================================================
# ¡LISTO PARA EMPEZAR!
# ============================================================================

# Ejecute uno de estos comandos:
#
# Opción 1 (Recomendada para principiantes):
# $ python demo.py
#
# Opción 2 (Para usuarios intermedios):
# $ python main.py --monitor
#
# Opción 3 (Directo):
# $ python monitor.py

# ¡Disfrute! 🚀
