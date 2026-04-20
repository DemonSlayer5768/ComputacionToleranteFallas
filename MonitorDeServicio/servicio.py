"""
Servicio Principal para el Sistema de Monitoreo

Este módulo implementa un servicio que se ejecuta continuamente y puede fallar
de manera inesperada (simulado aleatoriamente).
El servicio maneja señales del sistema (SIGINT, SIGTERM) para finalizar correctamente.
"""

import signal
import time
import random
import sys
import os
from logger import configurar_logger

# Configurar logger
logger = configurar_logger("SERVICIO", "servicio.log")

# Flag para controlar la ejecución
ejecutar = True


def manejador_senial(signum, frame):
    """
    Maneja señales del sistema (SIGINT, SIGTERM).
    Permite una finalización ordenada del servicio.
    
    Args:
        signum: Número de señal recibida
        frame: Frame actual
    """
    global ejecutar
    if signum == signal.SIGINT:
        logger.info("📍 Señal SIGINT recibida. Finalizando servicio correctamente...")
    elif signum == signal.SIGTERM:
        logger.info("📍 Señal SIGTERM recibida. Finalizando servicio correctamente...")
    
    ejecutar = False
    time.sleep(0.5)  # Dar tiempo para limpiar
    sys.exit(0)


def registrar_manejadores_seniales():
    """Registra los manejadores de señales del sistema."""
    signal.signal(signal.SIGINT, manejador_senial)
    signal.signal(signal.SIGTERM, manejador_senial)
    logger.debug("✓ Manejadores de señales registrados")


def tarea_periodica():
    """
    Ejecuta una tarea periódica del servicio.
    Simula un fallo aleatorio ocasional.
    
    Raises:
        RuntimeError: Simula un fallo del servicio
    """
    # Probabilidad de fallo: 5% en cada iteración
    probabilidad_fallo = 0.05
    
    if random.random() < probabilidad_fallo:
        error_aleatorio = random.choice([
            "Conexión perdida",
            "Timeout en base de datos",
            "Excepción no controlada",
            "Desbordamiento de memoria",
            "Error de I/O"
        ])
        raise RuntimeError(f"❌ Fallo simulado: {error_aleatorio}")


def ejecutar_servicio():
    """
    Función principal del servicio.
    Se ejecuta en un bucle infinito, realizando tareas periódicas.
    """
    logger.info("=" * 60)
    logger.info("🚀 SERVICIO PRINCIPAL INICIADO")
    logger.info(f"   PID: {os.getpid()}")
    logger.info(f"   Hora: {time.strftime('%Y-%m-%d %H:%M:%S')}")
    logger.info("=" * 60)
    
    registrar_manejadores_seniales()
    
    contador_iteraciones = 0
    
    try:
        while ejecutar:
            contador_iteraciones += 1
            
            try:
                # Realizar tarea
                logger.debug(f"⏱️  Ejecutando tarea #{contador_iteraciones}")
                tarea_periodica()
                
                # Registrar estado normal
                if contador_iteraciones % 10 == 0:  # Cada 10 iteraciones
                    logger.info(f"✅ Servicio funcionando normalmente - Iteración {contador_iteraciones}")
                
                # Intervalo entre tareas
                time.sleep(2)
                
            except RuntimeError as e:
                logger.error(f"⚠️  {str(e)}")
                logger.error(f"   El servicio fallará en 2 segundos...")
                time.sleep(2)
                raise
                
    except KeyboardInterrupt:
        logger.info("⏹️  Servicio interrumpido por usuario")
    except Exception as e:
        logger.critical(f"💥 Error crítico no controlado: {str(e)}")
        logger.critical(f"   Tipo de error: {type(e).__name__}")
        raise
    finally:
        logger.info("=" * 60)
        logger.info("❌ SERVICIO PRINCIPAL FINALIZADO")
        logger.info(f"   Iteraciones completadas: {contador_iteraciones}")
        logger.info("=" * 60)


if __name__ == "__main__":
    ejecutar_servicio()
