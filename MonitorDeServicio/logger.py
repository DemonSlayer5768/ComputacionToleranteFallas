"""
Módulo de Logging para el Sistema de Monitoreo de Servicios

Este módulo proporciona una configuración centralizada de logging para toda la aplicación.
Registra eventos en archivo y consola simultáneamente.
"""

import logging
import os
from datetime import datetime


def configurar_logger(nombre_app: str, archivo_log: str = None) -> logging.Logger:
    """
    Configura y retorna un logger para la aplicación.
    
    Args:
        nombre_app (str): Nombre de la aplicación/módulo
        archivo_log (str): Ruta del archivo de log. Si es None, crea uno con timestamp
        
    Returns:
        logging.Logger: Logger configurado
    """
    # Crear directorio de logs si no existe
    directorio_logs = "logs"
    if not os.path.exists(directorio_logs):
        os.makedirs(directorio_logs)
    
    # Determinar nombre del archivo de log
    if archivo_log is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        archivo_log = os.path.join(directorio_logs, f"{nombre_app}_{timestamp}.log")
    else:
        archivo_log = os.path.join(directorio_logs, archivo_log)
    
    # Crear logger
    logger = logging.getLogger(nombre_app)
    logger.setLevel(logging.DEBUG)
    
    # Evitar duplicar handlers si ya están configurados
    if logger.hasHandlers():
        return logger
    
    # Formato de logs
    formato = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Handler para archivo
    handler_archivo = logging.FileHandler(archivo_log, encoding='utf-8')
    handler_archivo.setLevel(logging.DEBUG)
    handler_archivo.setFormatter(formato)
    logger.addHandler(handler_archivo)
    
    # Handler para consola
    handler_consola = logging.StreamHandler()
    handler_consola.setLevel(logging.INFO)
    handler_consola.setFormatter(formato)
    logger.addHandler(handler_consola)
    
    return logger


def obtener_logger(nombre_app: str) -> logging.Logger:
    """
    Obtiene un logger ya configurado. Si no existe, lo crea.
    
    Args:
        nombre_app (str): Nombre de la aplicación/módulo
        
    Returns:
        logging.Logger: Logger configurado
    """
    logger = logging.getLogger(nombre_app)
    if not logger.hasHandlers():
        return configurar_logger(nombre_app)
    return logger
