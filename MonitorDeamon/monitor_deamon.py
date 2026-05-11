"""
Demonio monitor que supervisa y reinicia automáticamente la aplicación principal.
Implementa tolerancia a fallas mediante reinicio automático.
"""

import subprocess
import time
import sys
import signal
import os
from datetime import datetime

# Importar configuración de logs
from logger_config import setup_logger

# Configurar logger específico para el monitor
logger = setup_logger('MonitorDaemon')

class MonitorDaemon:
    """
    Demonio que monitorea la aplicación principal.
    Si detecta que el proceso ha muerto, lo reinicia automáticamente.
    """
    
    def __init__(self, script_path='main_app.py', check_interval=2):
        """
        Inicializa el monitor demonio.
        
        Args:
            script_path: Ruta al script de la aplicación principal
            check_interval: Intervalo en segundos entre verificaciones
        """
        self.script_path = script_path
        self.check_interval = check_interval
        self.process = None
        self.running = True
        self.restart_count = 0
        self.pid_file = '/tmp/main_app.pid'  # Archivo para almacenar PID
        
        logger.info(f"Monitor demonio inicializado - Script: {script_path}")
        logger.info(f"Intervalo de verificación: {check_interval} segundos")
    
    def start_main_app(self):
        """
        Inicia la aplicación principal como proceso hijo.
        Retorna el objeto Popen del proceso.
        """
        try:
            # Verificar si el script existe
            if not os.path.exists(self.script_path):
                logger.error(f"Script no encontrado: {self.script_path}")
                raise FileNotFoundError(f"No se encuentra {self.script_path}")
            
            # Iniciar proceso
            logger.info(f"Iniciando aplicación principal: {self.script_path}")
            process = subprocess.Popen(
                [sys.executable, self.script_path],
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                universal_newlines=True,
                bufsize=1
            )
            
            # Guardar PID en archivo para referencia
            with open(self.pid_file, 'w') as f:
                f.write(str(process.pid))
            
            logger.info(f"Aplicación principal iniciada - PID: {process.pid}")
            return process
            
        except Exception as e:
            logger.error(f"Error al iniciar aplicación: {str(e)}")
            return None
    
    def is_process_alive(self, process):
        """
        Verifica si el proceso sigue vivo.
        
        Args:
            process: Objeto Popen del proceso
            
        Returns:
            bool: True si el proceso está vivo, False en caso contrario
        """
        if process is None:
            return False
        
        # poll() retorna None si el proceso sigue ejecutando
        return process.poll() is None
    
    def monitor_loop(self):
        """
        Bucle principal de monitoreo.
        Verifica periódicamente el estado de la app y la reinicia si es necesario.
        """
        print("=" * 60)
        print("🔍 DEMONIO MONITOR INICIADO")
        print(f"📌 PID del monitor: {os.getpid()}")
        print(f"⏱️  Intervalo de verificación: {self.check_interval} segundos")
        print(f"🔄 Contador de reinicios: {self.restart_count}")
        print("=" * 60)
        print("\n✅ Monitor corriendo en segundo plano...\n")
        
        # Iniciar la aplicación por primera vez
        self.process = self.start_main_app()
        
        if self.process is None:
            logger.critical("No se pudo iniciar la aplicación principal")
            return
        
        last_status = "ONLINE"
        
        while self.running:
            try:
                # Verificar estado del proceso
                if not self.is_process_alive(self.process):
                    # Proceso ha muerto
                    if last_status != "OFFLINE":
                        logger.warning("APLICACIÓN PRINCIPAL DETECTADA COMO CAÍDA")
                        print("\n⚠️  [MONITOR] ¡Aplicación principal caída detectada!")
                        last_status = "OFFLINE"
                    
                    # Intentar reiniciar
                    self.restart_count += 1
                    logger.info(f"Intentando reinicio #{self.restart_count}")
                    print(f"🔄 [MONITOR] Reiniciando aplicación (Intento #{self.restart_count})...")
                    
                    # Esperar antes de reiniciar
                    time.sleep(2)
                    
                    # Reiniciar
                    self.process = self.start_main_app()
                    
                    if self.process and self.is_process_alive(self.process):
                        logger.info(f"APLICACIÓN REINICIADA EXITOSAMENTE - Nuevo PID: {self.process.pid}")
                        print(f"✅ [MONITOR] Aplicación reiniciada exitosamente - Nuevo PID: {self.process.pid}")
                        last_status = "ONLINE"
                    else:
                        logger.error("Fallo al reiniciar aplicación")
                        print("❌ [MONITOR] Error crítico: No se pudo reiniciar la aplicación")
                        time.sleep(5)  # Esperar más antes de reintentar
                
                else:
                    # Proceso OK
                    if last_status != "ONLINE":
                        print(f"✅ [MONITOR] Aplicación corriendo normalmente - PID: {self.process.pid}")
                        last_status = "ONLINE"
                
                # Mostrar estado periódicamente (cada 30 segundos aproximadamente)
                if int(time.time()) % 30 < self.check_interval:
                    status_icon = "🟢" if last_status == "ONLINE" else "🔴"
                    print(f"{status_icon} [MONITOR] Estado: {last_status} | Reinicios: {self.restart_count} | PID: {self.process.pid if self.process else 'N/A'}")
                
                # Esperar antes de siguiente verificación
                time.sleep(self.check_interval)
                
            except KeyboardInterrupt:
                logger.info("Interrupción de teclado recibida en monitor")
                break
            except Exception as e:
                logger.error(f"Error en bucle de monitoreo: {str(e)}")
                time.sleep(self.check_interval)
        
        self.cleanup()
    
    def cleanup(self):
        """
        Limpia recursos al cerrar el monitor.
        Termina la aplicación principal gracefulmente.
        """
        logger.info("Limpiando recursos...")
        print("\n🧹 Limpiando recursos...")
        
        if self.process and self.is_process_alive(self.process):
            logger.info(f"Terminando aplicación principal (PID: {self.process.pid})")
            self.process.terminate()
            
            # Esperar a que termine gracefulmente
            try:
                self.process.wait(timeout=5)
                logger.info("Aplicación principal terminada gracefulmente")
            except subprocess.TimeoutExpired:
                logger.warning("Forzando terminación de aplicación principal")
                self.process.kill()
        
        # Eliminar archivo PID
        if os.path.exists(self.pid_file):
            os.remove(self.pid_file)
        
        logger.info("Monitor demonio finalizado")
        print("👋 Demonio monitor finalizado")
    
    def stop(self):
        """
        Detiene el monitor gracefulmente.
        """
        logger.info("Deteniendo monitor...")
        self.running = False

def signal_handler(signum, frame):
    """
    Maneja señales del sistema para cerrar gracefulmente.
    """
    print(f"\n📡 Señal {signum} recibida. Cerrando monitor...")
    if hasattr(signal_handler, 'monitor'):
        signal_handler.monitor.stop()

if __name__ == "__main__":
    import argparse
    
    # Parsear argumentos de línea de comandos
    parser = argparse.ArgumentParser(description='Demonio monitor para tolerancia a fallas')
    parser.add_argument('--script', default='main_app.py', help='Script de la aplicación a monitorear')
    parser.add_argument('--interval', type=int, default=2, help='Intervalo de verificación en segundos')
    args = parser.parse_args()
    
    # Crear monitor
    monitor = MonitorDaemon(script_path=args.script, check_interval=args.interval)
    
    # Guardar referencia para signal handler
    signal_handler.monitor = monitor
    
    # Configurar manejo de señales
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    
    # Iniciar monitoreo
    try:
        monitor.monitor_loop()
    except KeyboardInterrupt:
        print("\n\n🛑 Interrupción de usuario detectada")
        monitor.stop()
    finally:
        print("\n📋 Revisa el log en logs/system.log para más detalles")