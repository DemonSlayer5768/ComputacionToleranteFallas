"""
Launcher para MonitorDeamon con Panel Web.
Ejecuta el monitor daemon y el servidor web Flask en paralelo.
"""

import sys
import argparse
import threading
import time
from datetime import datetime

# Importar componentes
from logger_config import setup_logger
from monitor_deamon import MonitorDaemon
from web_server import create_app

logger = setup_logger('WebDashboard')

class DashboardLauncher:
    """
    Lanzador que inicia el monitor y el servidor web en paralelo.
    """
    
    def __init__(self, script_path='main_app.py', check_interval=2, web_port=5000, web_host='0.0.0.0'):
        """
        Inicializa el lanzador.
        
        Args:
            script_path: Ruta al script a monitorear
            check_interval: Intervalo de verificación en segundos
            web_port: Puerto para el servidor web
            web_host: Host para el servidor web
        """
        self.script_path = script_path
        self.check_interval = check_interval
        self.web_port = web_port
        self.web_host = web_host
        self.monitor = None
        self.app = None
        
        logger.info(f"DashboardLauncher inicializado")
        logger.info(f"  Script: {script_path}")
        logger.info(f"  Check Interval: {check_interval}s")
        logger.info(f"  Web Server: {web_host}:{web_port}")
    
    def run(self):
        """
        Inicia el monitor y el servidor web.
        """
        print("\n" + "=" * 70)
        print("🚀 MONITORDAEMON CON PANEL WEB")
        print("=" * 70)
        print(f"📝 Script a monitorear: {self.script_path}")
        print(f"⏱️  Intervalo de verificación: {self.check_interval}s")
        print(f"🌐 Panel Web: http://{self.web_host}:{self.web_port}")
        print("=" * 70)
        print()
        
        # Crear el monitor daemon
        self.monitor = MonitorDaemon(
            script_path=self.script_path,
            check_interval=self.check_interval
        )
        
        # Crear la aplicación Flask
        self.app = create_app(self.monitor)
        
        # Thread para el monitor
        monitor_thread = threading.Thread(target=self._run_monitor, daemon=False)
        monitor_thread.start()
        
        # Thread para el servidor web
        web_thread = threading.Thread(target=self._run_web_server, daemon=False)
        web_thread.start()
        
        logger.info("Monitor y servidor web iniciados")
        
        try:
            # Esperar a que terminen los threads
            monitor_thread.join()
            web_thread.join()
        except KeyboardInterrupt:
            logger.info("Interrupción recibida, deteniendo...")
            self.monitor.stop()
            print("\n\n👋 Sistema detenido")
    
    def _run_monitor(self):
        """
        Ejecuta el monitor en un thread separado.
        """
        try:
            self.monitor.monitor_loop()
        except Exception as e:
            logger.error(f"Error en monitor loop: {str(e)}")
    
    def _run_web_server(self):
        """
        Ejecuta el servidor web en un thread separado.
        """
        try:
            logger.info(f"Iniciando servidor web en {self.web_host}:{self.web_port}")
            print(f"✅ Servidor web iniciado en http://localhost:{self.web_port}")
            print()
            
            self.app.run(
                host=self.web_host,
                port=self.web_port,
                debug=False,
                use_reloader=False,
                threaded=True
            )
        except Exception as e:
            logger.error(f"Error en servidor web: {str(e)}")


def main():
    """
    Función principal.
    """
    parser = argparse.ArgumentParser(
        description='MonitorDeamon con Panel Web - Sistema de Tolerancia a Fallas',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos:
  python web_dashboard.py                                    # Valores por defecto
  python web_dashboard.py --interval 1 --port 8080           # Intervalo 1s, puerto 8080
  python web_dashboard.py --script my_app.py --port 3000     # Aplicación personalizada
        """
    )
    
    parser.add_argument(
        '--script',
        type=str,
        default='main_app.py',
        help='Script de la aplicación a monitorear (default: main_app.py)'
    )
    
    parser.add_argument(
        '--interval',
        type=int,
        default=2,
        help='Intervalo de verificación en segundos (default: 2)'
    )
    
    parser.add_argument(
        '--port',
        type=int,
        default=5000,
        help='Puerto para el servidor web (default: 5000)'
    )
    
    parser.add_argument(
        '--host',
        type=str,
        default='0.0.0.0',
        help='Host para el servidor web (default: 0.0.0.0)'
    )
    
    args = parser.parse_args()
    
    # Validaciones
    if args.interval < 1 or args.interval > 60:
        print("❌ Error: El intervalo debe estar entre 1 y 60 segundos")
        sys.exit(1)
    
    if args.port < 1 or args.port > 65535:
        print("❌ Error: El puerto debe estar entre 1 y 65535")
        sys.exit(1)
    
    # Crear y ejecutar el lanzador
    launcher = DashboardLauncher(
        script_path=args.script,
        check_interval=args.interval,
        web_port=args.port,
        web_host=args.host
    )
    
    launcher.run()


if __name__ == '__main__':
    main()
