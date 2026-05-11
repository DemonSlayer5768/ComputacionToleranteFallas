"""
Configuración centralizada del sistema de logging.
Todo el sistema usa esta misma configuración para mantener consistencia.
"""

import logging
import os
from datetime import datetime

def setup_logger(name: str, log_file: str = 'logs/system.log'):
    """
    Configura y retorna un logger con formato consistente.
    
    Args:
        name: Nombre del módulo (__name__)
        log_file: Ruta al archivo de log
    
    Returns:
        logging.Logger: Logger configurado
    """
    # Crear directorio de logs si no existe
    os.makedirs(os.path.dirname(log_file), exist_ok=True)
    
    # Configurar formato de log
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Handler para archivo
    file_handler = logging.FileHandler(log_file, encoding='utf-8')
    file_handler.setFormatter(formatter)
    
    # Handler para consola (solo niveles importantes)
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    console_handler.setLevel(logging.WARNING)
    
    # Configurar logger
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    return logger