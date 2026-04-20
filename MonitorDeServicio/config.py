"""
Archivo de Configuración del Sistema de Monitoreo

Este archivo centraliza todos los parámetros configurables del sistema.
Modifique estos valores según sus necesidades.
"""

# ============================================================================
# CONFIGURACIÓN DEL MONITOR
# ============================================================================

# Intervalo de verificación del estado del servicio (segundos)
# Cuanto menor, más responsivo pero más consumo de CPU
MONITOR_INTERVALO_VERIFICACION = 3

# Número máximo de reintentos en la ventana de tiempo
# Previene bucles infinitos de reintentos
MONITOR_LIMITE_REINTENTOS = 10

# Tiempo de espera antes de reintentar (segundos)
# Permite que recursos se liberen antes de reintentar
MONITOR_TIEMPO_ESPERA_REINICIO = 5

# Ventana de tiempo para contar reintentos (segundos)
# Si pasan este tiempo sin fallos, se resetea el contador
MONITOR_TIEMPO_VENTANA_REINICIO = 60

# ============================================================================
# CONFIGURACIÓN DEL SERVICIO
# ============================================================================

# Intervalo entre tareas del servicio (segundos)
# Cuanto menor, más "ocupado" estará el servicio
SERVICIO_INTERVALO_TAREA = 2

# Probabilidad de fallo en cada iteración (0.0 a 1.0)
# 0.05 = 5% de probabilidad de fallo por iteración
SERVICIO_PROBABILIDAD_FALLO = 0.05

# Mensajes de error simulados (seleccionados aleatoriamente)
SERVICIO_ERRORES_SIMULADOS = [
    "Conexión perdida",
    "Timeout en base de datos",
    "Excepción no controlada",
    "Desbordamiento de memoria",
    "Error de I/O",
    "Fallo en validación de datos",
    "Recurso no disponible",
    "Limite de intentos alcanzado"
]

# ============================================================================
# CONFIGURACIÓN DE LOGGING
# ============================================================================

# Directorio donde se guardarán los logs
LOGGING_DIRECTORIO = "logs"

# Nivel de logging en archivo (DEBUG, INFO, WARNING, ERROR, CRITICAL)
LOGGING_NIVEL_ARCHIVO = "DEBUG"

# Nivel de logging en consola
LOGGING_NIVEL_CONSOLA = "INFO"

# Formato de las líneas de log
LOGGING_FORMATO = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

# Formato de fecha/hora
LOGGING_FECHA_FORMATO = "%Y-%m-%d %H:%M:%S"

# ============================================================================
# CONFIGURACIÓN DE SEÑALES
# ============================================================================

# Tiempo de espera para que el proceso finalice después de SIGTERM (segundos)
# Si no responde, se envía SIGKILL
SIGNAL_TIMEOUT_TERMINACION = 3

# ============================================================================
# PRESETS - Configuraciones predefinidas
# ============================================================================

# Para desarrollo (más sensible a fallos, verificación más frecuente)
PRESET_DESARROLLO = {
    "monitor_intervalo": 1,
    "monitor_limite_reintentos": 20,
    "servicio_probabilidad_fallo": 0.10,
    "servicio_intervalo_tarea": 1
}

# Para producción (más tolerante, menos verificaciones)
PRESET_PRODUCCION = {
    "monitor_intervalo": 10,
    "monitor_limite_reintentos": 5,
    "servicio_probabilidad_fallo": 0.01,
    "servicio_intervalo_tarea": 5
}

# Para testing (comportamiento predecible)
PRESET_TESTING = {
    "monitor_intervalo": 2,
    "monitor_limite_reintentos": 3,
    "servicio_probabilidad_fallo": 0.50,
    "servicio_intervalo_tarea": 1
}

# ============================================================================
# FUNCIONES DE UTILIDAD
# ============================================================================

def obtener_preset(nombre):
    """
    Obtiene un preset de configuración predefinido.
    
    Args:
        nombre (str): "desarrollo", "produccion" o "testing"
        
    Returns:
        dict: Configuración del preset
    """
    presets = {
        "desarrollo": PRESET_DESARROLLO,
        "produccion": PRESET_PRODUCCION,
        "testing": PRESET_TESTING
    }
    return presets.get(nombre.lower(), {})


def crear_configuracion_personalizada(**kwargs):
    """
    Crea una configuración personalizada.
    
    Ejemplo:
        config = crear_configuracion_personalizada(
            monitor_intervalo=5,
            servicio_probabilidad_fallo=0.1
        )
    """
    config = {
        "monitor_intervalo": MONITOR_INTERVALO_VERIFICACION,
        "monitor_limite_reintentos": MONITOR_LIMITE_REINTENTOS,
        "monitor_tiempo_espera": MONITOR_TIEMPO_ESPERA_REINICIO,
        "monitor_ventana_tiempo": MONITOR_TIEMPO_VENTANA_REINICIO,
        "servicio_intervalo": SERVICIO_INTERVALO_TAREA,
        "servicio_probabilidad": SERVICIO_PROBABILIDAD_FALLO,
        "logging_directorio": LOGGING_DIRECTORIO
    }
    config.update(kwargs)
    return config


# ============================================================================
# APLICAR PRESET (Descomentar la línea deseada)
# ============================================================================

# import config
# config = config.obtener_preset("desarrollo")

# O usar la función para personalizar

# Ejemplo en main.py:
#   from config import MONITOR_INTERVALO_VERIFICACION
#   print(f"Intervalo: {MONITOR_INTERVALO_VERIFICACION}s")
