# 🚀 MonitorDeamon - Panel Web

## Instalación

Instala las dependencias necesarias:

```bash
pip install -r requirements.txt
```

**Dependencias principales:**

- Flask 2.3.0+ - Framework web
- Flask-CORS 4.0.0+ - CORS para API
- psutil 5.9.0+ - Métricas del sistema
- colorama 0.4.6+ - Colores en consola

## ▶️ Uso

### Iniciar el Panel Web con Monitor

```bash
python web_dashboard.py
```

Luego abre http://localhost:5000 en tu navegador.

### Opciones de línea de comandos

```bash
python web_dashboard.py [opciones]

Opciones:
  --interval N      Intervalo de verificación en segundos (default: 2)
  --script RUTA     Script a monitorear (default: main_app.py)
  --port PUERTO     Puerto web (default: 5000)
  --host HOST       Host del servidor (default: 0.0.0.0)

Ejemplos:
  python web_dashboard.py --interval 1 --port 8080
  python web_dashboard.py --script mi_app.py --port 3000
```

## 🎨 Características del Dashboard

### Monitoreo en Tiempo Real

✅ Estado del proceso (Online/Offline)
✅ CPU y memoria en vivo
✅ Threads activos
✅ Contador de reinicios
✅ Uptime del monitor

### Gráficos

✅ Historial de CPU (últimas 20 mediciones)
✅ Historial de memoria
✅ Actualización automática cada 2 segundos

### Controles

✅ Pausar/Reanudar monitoreo
✅ Reiniciar proceso manualmente
✅ Cambiar intervalo de verificación
✅ Ver logs en tiempo real

### Interfaz

✅ Diseño dark-mode moderno
✅ Responsive (funciona en móviles)
✅ Actualización automática en vivo
✅ Animaciones suaves

## 📊 API REST

El dashboard expone una API REST que puedes usar para integración:

```bash
# Obtener estado actual
curl http://localhost:5000/api/status

# Obtener historial de métricas
curl http://localhost:5000/api/history

# Pausar monitor
curl -X POST http://localhost:5000/api/pause

# Reanudar monitor
curl -X POST http://localhost:5000/api/resume

# Reiniciar proceso
curl -X POST http://localhost:5000/api/restart

# Cambiar intervalo
curl -X PUT http://localhost:5000/api/config/interval \
  -H "Content-Type: application/json" \
  -d '{"interval": 5}'
```

## 🖥️ Estructura de Archivos

```
.
├── web_dashboard.py          # Script principal (Monitor + Web)
├── web_server.py             # Servidor Flask y API
├── monitor_deamon.py         # Monitor daemon
├── main_app.py               # Aplicación a monitorear
├── logger_config.py          # Configuración de logs
├── templates/
│   └── index.html            # HTML del dashboard
├── static/
│   ├── css/
│   │   └── style.css        # Estilos
│   └── js/
│       └── dashboard.js      # Lógica del dashboard
└── logs/
    └── system.log            # Logs del sistema
```

## 🔧 Solución de Problemas

### Puerto ya está en uso

```bash
python web_dashboard.py --port 8080
```

### La aplicación monitorizada no inicia

- Verifica que `main_app.py` existe
- Usa `--script ruta/a/tu/app.py`
- Revisa los logs en `logs/system.log`

### El dashboard no se actualiza

- Recarga la página (F5)
- Comprueba que el servidor está corriendo
- Verifica la consola del navegador para errores

## 📝 Notas

- Los logs se guardan en `logs/system.log`
- El historial de métricas se guarda en memoria (máximo 100 puntos)
- El intervalo de verificación puede cambiarse en vivo desde el panel
- El monitor continúa funcionando aunque se cierre el navegador

## 🎯 Caso de Uso

Perfecto para:

- 🛠️ Monitorear aplicaciones críticas
- 📊 Visualizar uso de recursos en tiempo real
- 🔄 Reiniciar procesos automáticamente
- 📈 Analizar tendencias de desempeño
- 🎓 Aprender sobre tolerancia a fallas

¡Disfruta tu sistema de monitoreo! 🎉
