"""
Servidor web Flask que proporciona un panel de control para el MonitorDeamon.
Expone una API REST para monitoreo en tiempo real y control del demonio.
"""

import json
import threading
import psutil
import os
from datetime import datetime
from flask import Flask, render_template, jsonify, request
from flask_cors import CORS

# Importar configuración de logs
from logger_config import setup_logger

logger = setup_logger('WebServer')

# Variable global para almacenar referencia al MonitorDaemon
global_monitor = None

class MonitorAPI:
    """
    API que expone métricas y controles del MonitorDaemon.
    """
    
    def __init__(self, monitor_daemon):
        """
        Inicializa la API con referencia al monitor.
        
        Args:
            monitor_daemon: Instancia de MonitorDaemon
        """
        self.monitor = monitor_daemon
        self.start_time = datetime.now()
        self.metrics_history = []
        self.max_history = 100
    
    def get_status(self):
        """
        Retorna el estado actual del monitor y su proceso supervisado.
        
        Returns:
            dict: Estado actual con métricas
        """
        is_alive = self.monitor.process and self.monitor.is_process_alive(self.monitor.process)
        
        status = {
            'monitor_running': self.monitor.running,
            'process_alive': is_alive,
            'status': '🟢 Online' if is_alive else '🔴 Offline',
            'process_pid': self.monitor.process.pid if self.monitor.process else None,
            'restart_count': self.monitor.restart_count,
            'check_interval': self.monitor.check_interval,
            'uptime_seconds': (datetime.now() - self.start_time).total_seconds(),
            'timestamp': datetime.now().isoformat()
        }
        
        # Obtener métricas de CPU y memoria del proceso supervisado
        if is_alive and self.monitor.process:
            try:
                proc = psutil.Process(self.monitor.process.pid)
                status['cpu_percent'] = proc.cpu_percent(interval=0.1)
                status['memory_mb'] = proc.memory_info().rss / (1024 * 1024)
                status['num_threads'] = proc.num_threads()
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                status['cpu_percent'] = 0
                status['memory_mb'] = 0
                status['num_threads'] = 0
        else:
            status['cpu_percent'] = 0
            status['memory_mb'] = 0
            status['num_threads'] = 0
        
        # Guardar en historial
        self._add_to_history(status)
        
        return status
    
    def _add_to_history(self, status):
        """
        Añade estado al historial de métricas.
        
        Args:
            status: Estado a guardar
        """
        history_entry = {
            'timestamp': status['timestamp'],
            'cpu_percent': status['cpu_percent'],
            'memory_mb': status['memory_mb'],
            'status': status['status'],
            'restart_count': status['restart_count']
        }
        
        self.metrics_history.append(history_entry)
        
        # Limitar tamaño del historial
        if len(self.metrics_history) > self.max_history:
            self.metrics_history.pop(0)
    
    def get_metrics_history(self):
        """
        Retorna el historial de métricas.
        
        Returns:
            list: Historial de métricas
        """
        return self.metrics_history
    
    def pause_monitor(self):
        """
        Pausa el monitoreo (detiene sin terminar el proceso).
        
        Returns:
            dict: Resultado de la operación
        """
        try:
            self.monitor.running = False
            logger.info("Monitor pausado vía web")
            return {'success': True, 'message': 'Monitor pausado'}
        except Exception as e:
            logger.error(f"Error al pausar monitor: {str(e)}")
            return {'success': False, 'message': str(e)}
    
    def resume_monitor(self):
        """
        Reanuda el monitoreo.
        
        Returns:
            dict: Resultado de la operación
        """
        try:
            self.monitor.running = True
            logger.info("Monitor reanudado vía web")
            return {'success': True, 'message': 'Monitor reanudado'}
        except Exception as e:
            logger.error(f"Error al reanudar monitor: {str(e)}")
            return {'success': False, 'message': str(e)}
    
    def restart_process(self):
        """
        Reinicia el proceso supervisado manualmente.
        
        Returns:
            dict: Resultado de la operación
        """
        try:
            if self.monitor.process and self.monitor.is_process_alive(self.monitor.process):
                self.monitor.process.terminate()
                self.monitor.process.wait(timeout=3)
            
            self.monitor.process = self.monitor.start_main_app()
            logger.info("Proceso reiniciado manualmente vía web")
            return {'success': True, 'message': 'Proceso reiniciado'}
        except Exception as e:
            logger.error(f"Error al reiniciar proceso: {str(e)}")
            return {'success': False, 'message': str(e)}
    
    def set_check_interval(self, interval):
        """
        Cambia el intervalo de verificación.
        
        Args:
            interval: Nuevo intervalo en segundos
            
        Returns:
            dict: Resultado de la operación
        """
        try:
            if interval < 1 or interval > 60:
                return {'success': False, 'message': 'Intervalo debe estar entre 1 y 60 segundos'}
            
            self.monitor.check_interval = interval
            logger.info(f"Intervalo de verificación cambiado a {interval}s vía web")
            return {'success': True, 'message': f'Intervalo actualizado a {interval}s'}
        except Exception as e:
            logger.error(f"Error al cambiar intervalo: {str(e)}")
            return {'success': False, 'message': str(e)}


def create_app(monitor_daemon):
    """
    Crea y configura la aplicación Flask.
    
    Args:
        monitor_daemon: Instancia de MonitorDaemon
        
    Returns:
        Flask: Aplicación Flask configurada
    """
    # Crear carpeta templates si no existe
    os.makedirs('templates', exist_ok=True)
    
    app = Flask(__name__, 
                static_folder='static', 
                template_folder='templates')
    CORS(app)
    
    # Crear API
    api = MonitorAPI(monitor_daemon)
    
    # Rutas de la aplicación
    
    @app.route('/')
    def index():
        """Sirve el dashboard principal."""
        return render_template('index.html')
    
    @app.route('/api/status')
    def get_status():
        """Obtiene el estado actual del monitor."""
        return jsonify(api.get_status())
    
    @app.route('/api/history')
    def get_history():
        """Obtiene el historial de métricas."""
        return jsonify(api.get_metrics_history())
    
    @app.route('/api/pause', methods=['POST'])
    def pause():
        """Pausa el monitor."""
        result = api.pause_monitor()
        return jsonify(result), 200 if result['success'] else 400
    
    @app.route('/api/resume', methods=['POST'])
    def resume():
        """Reanuda el monitor."""
        result = api.resume_monitor()
        return jsonify(result), 200 if result['success'] else 400
    
    @app.route('/api/restart', methods=['POST'])
    def restart():
        """Reinicia el proceso supervisado."""
        result = api.restart_process()
        return jsonify(result), 200 if result['success'] else 400
    
    @app.route('/api/config/interval', methods=['PUT'])
    def set_interval():
        """Cambia el intervalo de verificación."""
        data = request.get_json()
        interval = data.get('interval', 2)
        result = api.set_check_interval(interval)
        return jsonify(result), 200 if result['success'] else 400
    
    @app.route('/api/system')
    def system_info():
        """Obtiene información del sistema."""
        try:
            return jsonify({
                'cpu_count': psutil.cpu_count(),
                'memory_total_gb': psutil.virtual_memory().total / (1024**3),
                'memory_available_gb': psutil.virtual_memory().available / (1024**3),
                'disk_usage_percent': psutil.disk_usage('/').percent
            })
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    return app


if __name__ == '__main__':
    print("⚠️  Este módulo debe ser ejecutado desde web_dashboard.py")
    print("Uso: python web_dashboard.py")
