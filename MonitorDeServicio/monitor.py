"""
Monitor/Demonio del Sistema de Monitoreo de Servicios

Este módulo implementa un monitor que:
- Inicia el servicio principal automáticamente
- Verifica periódicamente el estado del servicio
- Reinicia automáticamente si detecta un fallo
- Implementa tolerancia a fallas con límite de reintentos
- Maneja señales del sistema para finalización ordenada
"""

import subprocess
import time
import signal
import sys
import os
from datetime import datetime, timedelta
from logger import configurar_logger

# Configurar logger
logger = configurar_logger("MONITOR", "monitor.log")

# Configuración del monitor
INTERVALO_VERIFICACION = 3  # Segundos entre verificaciones
LIMITE_REINTENTOS = 10  # Máximo número de reinicios
TIEMPO_ESPERA_REINICIO = 5  # Segundos antes de reintentar
TIEMPO_VENTANA_REINICIO = 60  # Ventana de tiempo (segundos) para contar reintentos

# Variables de estado
proceso = None
ejecucion_activa = True
reintentos_recientes = []


def manejador_senial_monitor(signum, frame):
    """
    Maneja señales del sistema para el monitor.
    Permite una finalización ordenada, matando el proceso hijo si existe.
    
    Args:
        signum: Número de señal recibida
        frame: Frame actual
    """
    global ejecucion_activa, proceso
    
    if signum == signal.SIGINT:
        logger.info("📍 Señal SIGINT recibida en monitor. Finalizando...")
    elif signum == signal.SIGTERM:
        logger.info("📍 Señal SIGTERM recibida en monitor. Finalizando...")
    
    ejecucion_activa = False
    
    # Terminar el proceso hijo si existe
    if proceso is not None:
        try:
            logger.info(f"🔪 Terminando proceso hijo (PID: {proceso.pid})...")
            proceso.terminate()
            
            # Esperar a que termine gracefully
            try:
                proceso.wait(timeout=3)
                logger.info(f"✓ Proceso hijo terminado correctamente")
            except subprocess.TimeoutExpired:
                logger.warning(f"⚠️  Proceso no respondió. Forzando kill...")
                proceso.kill()
                logger.info(f"✓ Proceso forzadamente terminado")
        except Exception as e:
            logger.error(f"Error al terminar proceso: {str(e)}")
    
    logger.info("=" * 60)
    logger.info("❌ MONITOR FINALIZADO")
    logger.info("=" * 60)
    sys.exit(0)


def registrar_manejadores_monitor():
    """Registra los manejadores de señales para el monitor."""
    signal.signal(signal.SIGINT, manejador_senial_monitor)
    signal.signal(signal.SIGTERM, manejador_senial_monitor)
    logger.debug("✓ Manejadores de señales del monitor registrados")


def limpiar_reintentos_antiguos():
    """
    Elimina los reintentos que ocurrieron fuera de la ventana de tiempo.
    Esto permite que el sistema se recupere después de un período sin fallos.
    """
    global reintentos_recientes
    ahora = datetime.now()
    reintentos_recientes = [
        timestamp for timestamp in reintentos_recientes
        if (ahora - timestamp).total_seconds() < TIEMPO_VENTANA_REINICIO
    ]


def verificar_limite_reintentos():
    """
    Verifica si se ha excedido el límite de reintentos en la ventana de tiempo.
    
    Returns:
        bool: True si se excedió el límite, False en caso contrario
    """
    limpiar_reintentos_antiguos()
    return len(reintentos_recientes) >= LIMITE_REINTENTOS


def registrar_reintento():
    """Registra un nuevo intento de reinicio con timestamp actual."""
    global reintentos_recientes
    reintentos_recientes.append(datetime.now())


def iniciar_servicio():
    """
    Inicia el servicio principal como un proceso hijo.
    
    Returns:
        subprocess.Popen: Objeto del proceso iniciado
    """
    logger.info(f"🚀 Iniciando servicio principal...")
    try:
        proceso = subprocess.Popen(
            [sys.executable, "servicio.py"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        logger.info(f"✓ Servicio iniciado exitosamente - PID: {proceso.pid}")
        return proceso
    except FileNotFoundError:
        logger.error("❌ No se encontró servicio.py en el directorio actual")
        sys.exit(1)
    except Exception as e:
        logger.error(f"❌ Error al iniciar servicio: {str(e)}")
        return None


def verificar_estado_proceso(proc):
    """
    Verifica el estado del proceso.
    
    Args:
        proc: Objeto del proceso a verificar
        
    Returns:
        bool: True si el proceso está ejecutándose, False si ha terminado
    """
    if proc is None:
        return False
    
    estado = proc.poll()
    # poll() retorna None si el proceso está ejecutándose
    return estado is None


def ejecutar_monitor():
    """
    Función principal del monitor.
    Inicia el servicio y lo supervisa continuamente.
    """
    global proceso, ejecucion_activa
    
    logger.info("=" * 60)
    logger.info("🔍 MONITOR DE SERVICIOS INICIADO")
    logger.info(f"   PID Monitor: {os.getpid()}")
    logger.info(f"   Intervalo de verificación: {INTERVALO_VERIFICACION}s")
    logger.info(f"   Límite de reintentos: {LIMITE_REINTENTOS}")
    logger.info(f"   Ventana de reintentos: {TIEMPO_VENTANA_REINICIO}s")
    logger.info("=" * 60)
    
    registrar_manejadores_monitor()
    
    # Iniciar servicio
    proceso = iniciar_servicio()
    if proceso is None:
        logger.critical("❌ No se pudo iniciar el servicio. Abortando monitor.")
        sys.exit(1)
    
    ultima_verificacion = time.time()
    contador_ciclos = 0
    
    try:
        while ejecucion_activa:
            contador_ciclos += 1
            tiempo_actual = time.time()
            
            # Verificar estado del proceso
            if not verificar_estado_proceso(proceso):
                codigo_salida = proceso.returncode
                logger.error(f"💥 FALLO DETECTADO - El servicio ha terminado")
                logger.error(f"   Código de salida: {codigo_salida}")
                logger.error(f"   Número de reintentos recientes: {len(reintentos_recientes)}")
                
                # Verificar límite de reintentos
                if verificar_limite_reintentos():
                    logger.critical("❌ SE EXCEDIÓ LÍMITE DE REINTENTOS")
                    logger.critical(f"   Máximo permitido: {LIMITE_REINTENTOS} en {TIEMPO_VENTANA_REINICIO}s")
                    logger.critical("   El servicio no puede ser reiniciado automáticamente.")
                    logger.critical("   Intervención manual requerida.")
                    ejecucion_activa = False
                    break
                
                # Registrar reintento
                registrar_reintento()
                logger.warning(f"🔄 REINICIANDO SERVICIO en {TIEMPO_ESPERA_REINICIO}s...")
                logger.warning(f"   Intento #{len(reintentos_recientes)}/{LIMITE_REINTENTOS}")
                
                # Esperar antes de reintentar
                time.sleep(TIEMPO_ESPERA_REINICIO)
                
                # Reiniciar servicio
                proceso = iniciar_servicio()
                if proceso is None:
                    logger.error("❌ Error al reiniciar servicio. Reintentando...")
                    continue
            
            # Registrar estado periódicamente
            if (tiempo_actual - ultima_verificacion) >= 30:
                limpiar_reintentos_antiguos()
                logger.info(
                    f"✅ Monitor funcionando - Ciclo #{contador_ciclos}, "
                    f"PID servicio: {proceso.pid if proceso else 'N/A'}, "
                    f"Reintentos recientes: {len(reintentos_recientes)}"
                )
                ultima_verificacion = tiempo_actual
            
            # Intervalo de verificación
            time.sleep(INTERVALO_VERIFICACION)
    
    except KeyboardInterrupt:
        logger.info("⏹️  Monitor interrumpido por usuario")
    except Exception as e:
        logger.critical(f"💥 Error crítico en monitor: {str(e)}")
        raise
    finally:
        # Finalización ordenada
        if proceso is not None and verificar_estado_proceso(proceso):
            try:
                logger.info("🔪 Terminando proceso del servicio...")
                proceso.terminate()
                try:
                    proceso.wait(timeout=3)
                except subprocess.TimeoutExpired:
                    logger.warning("Forzando kill del proceso...")
                    proceso.kill()
            except Exception as e:
                logger.error(f"Error durante finalización: {str(e)}")
        
        logger.info("=" * 60)
        logger.info("❌ MONITOR FINALIZADO")
        logger.info(f"   Ciclos completados: {contador_ciclos}")
        logger.info("=" * 60)


if __name__ == "__main__":
    ejecutar_monitor()
