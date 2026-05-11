"""
Aplicación principal que simula un servicio crítico.
Incluye fallas aleatorias para demostrar la tolerancia a fallas.
"""

import time
import random
import sys
import signal
from datetime import datetime

# Importar configuración de logs
from logger_config import setup_logger

# Configurar logger específico para la app principal
logger = setup_logger('MainApp')

class MainApplication:
    """
    Aplicación principal que realiza tareas simuladas.
    Puede fallar aleatoriamente para probar el monitor.
    """
    
    def __init__(self):
        """Inicializa la aplicación"""
        self.running = True
        self.iteration = 0
        self.failure_probability = 0.3  # 30% de probabilidad de falla
        logger.info("Aplicación principal inicializada")
        
        # Configurar manejo de señales para cierre graceful
        signal.signal(signal.SIGINT, self.handle_shutdown)
        signal.signal(signal.SIGTERM, self.handle_shutdown)
    
    def handle_shutdown(self, signum, frame):
        """
        Maneja señales de terminación para cerrar gracefulmente.
        
        Args:
            signum: Número de señal
            frame: Frame de ejecución actual
        """
        logger.info(f"Recibida señal {signum}, cerrando aplicación...")
        self.running = False
    
    def simulate_work(self):
        """
        Simula el trabajo de la aplicación.
        Incrementa contador y muestra estado.
        """
        self.iteration += 1
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        # Simular diferentes tipos de operaciones
        operation_type = random.choice(['DB_QUERY', 'API_CALL', 'FILE_IO', 'CALCULATION'])
        
        print(f"[{timestamp}] 🟢 App funcionando - Iteración {self.iteration} - Operación: {operation_type}")
        logger.info(f"Iteración {self.iteration} - Realizando {operation_type}")
        
        # Simular tiempo de procesamiento variable
        time.sleep(random.uniform(0.5, 1.5))
    
    def check_for_random_failure(self):
        """
        Verifica si debe ocurrir una falla aleatoria.
        Retorna True si hay falla, False en caso contrario.
        """
        if random.random() < self.failure_probability:
            failure_type = random.choice(['MEMORY_ERROR', 'CONNECTION_LOST', 'CRASH'])
            print(f"\n💥 FALLA SIMULADA: {failure_type}")
            logger.error(f"Falla simulada detectada: {failure_type}")
            return True
        return False
    
    def run(self):
        """
        Bucle principal de la aplicación.
        Ejecuta trabajo continuamente hasta que ocurre falla o se recibe señal.
        """
        logger.info("Aplicación principal iniciada - PID: {}".format(os.getpid()))
        print("=" * 60)
        print("🚀 APLICACIÓN PRINCIPAL INICIADA")
        print(f"📌 PID: {os.getpid()}")
        print("⚠️  La aplicación fallará aleatoriamente cada 10-20 segundos")
        print("=" * 60)
        
        try:
            while self.running:
                # Simular trabajo normal
                self.simulate_work()
                
                # Verificar si ocurre falla
                if self.check_for_random_failure():
                    logger.critical("Aplicación principal CRASH! Simulando fallo...")
                    print("\n❌ APLICACIÓN DETENIDA - FALLA SIMULADA")
                    sys.exit(1)  # Salir con código de error
                
                # Pequeña pausa entre iteraciones
                time.sleep(0.5)
                
        except KeyboardInterrupt:
            logger.info("Interrupción de teclado recibida")
            print("\n📴 Cerrando aplicación por solicitud del usuario...")
        except Exception as e:
            logger.error(f"Error no manejado: {str(e)}")
            print(f"\n❌ Error fatal: {str(e)}")
            sys.exit(1)
        finally:
            logger.info("Aplicación principal finalizada")
            print("👋 Aplicación principal terminada\n")

if __name__ == "__main__":
    import os
    app = MainApplication()
    app.run()