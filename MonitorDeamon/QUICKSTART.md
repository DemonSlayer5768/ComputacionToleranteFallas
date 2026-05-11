# 🚀 Quick Start - MonitorDeamon Web Dashboard

## ⚡ Inicio Rápido (2 minutos)

### 1️⃣ Instalar Dependencias

```bash
pip install -r requirements.txt
```

### 2️⃣ Ejecutar el Dashboard

```bash
python web_dashboard.py
```

### 3️⃣ Abrir en Navegador

Abre: **http://localhost:5000**

## 🎯 Pantalla Principal

El dashboard muestra:

```
┌─────────────────────────────────────────┐
│  🔍 MonitorDeamon  │  Hora: 14:23:45     │
├─────────────────────────────────────────┤
│ ● Online  │ 5 Reinicios │ 00:15:30 Uptime│
├─────────────────────────────────────────┤
│ CPU: 23.5% ████░░░░░  │  Memoria: 145 MB │
│ Threads: 8           │  Intervalo: 2s   │
├─────────────────────────────────────────┤
│ [Pausar] [Reiniciar] [Cambiar Intervalo]│
├─────────────────────────────────────────┤
│ 📊 Gráficos de CPU y Memoria            │
├─────────────────────────────────────────┤
│ 📝 [13:45] ✅ Proceso reiniciado      │
│ [13:44] ✅ Monitoreo reanudado         │
└─────────────────────────────────────────┘
```

## 🎮 Controles

| Botón                    | Función                                     |
| ------------------------ | ------------------------------------------- |
| **⏸️ Pausar Monitor**    | Detiene verificaciones sin terminar proceso |
| **▶️ Reanudar Monitor**  | Reanuda verificaciones de salud             |
| **🔄 Reiniciar Proceso** | Reinicia manual el proceso supervisado      |
| **⏱️ Cambiar Intervalo** | Ajusta tiempo entre verificaciones (1-60s)  |

## 📊 Métricas

### En Vivo

- 🟢/🔴 **Estado**: Online (verde) / Offline (rojo)
- 📈 **CPU**: Porcentaje actual con barra de progreso
- 💾 **Memoria**: MB actual con barra de progreso
- 🧵 **Threads**: Número de hilos activos
- 🔄 **Reinicios**: Total de veces reiniciado
- ⏱️ **Uptime**: Tiempo que lleva corriendo

### Historial

- 📉 **Gráficos**: CPU y memoria (últimas 20 mediciones)
- 📋 **Actualización**: Cada 2 segundos automáticamente
- 🔍 **Zoom**: Hover sobre el gráfico para ver detalles

## 📝 Logs

Todos los eventos aparecen en **Eventos Recientes**:

```
[14:23:45] ✅ Dashboard iniciado
[14:23:50] 🟢 Aplicación en línea - PID: 12345
[14:24:15] 💥 Falla detectada
[14:24:17] 🔄 Reiniciando... (Intento #1)
[14:24:19] ✅ Proceso reiniciado - Nuevo PID: 12356
```

## ⚙️ Opciones Avanzadas

### Cambiar Puerto

```bash
python web_dashboard.py --port 8080
# Abre: http://localhost:8080
```

### Cambiar Intervalo Inicial

```bash
python web_dashboard.py --interval 1
# Verificará cada 1 segundo
```

### Monitorear Otra Aplicación

```bash
python web_dashboard.py --script mi_app.py
```

### Combinar Opciones

```bash
python web_dashboard.py --script app.py --interval 1 --port 3000
# Monitorea app.py, cada 1s, en puerto 3000
```

## 🔌 API REST (Integración)

Puedes usar los endpoints desde cualquier aplicación:

```bash
# Ver estado actual
curl http://localhost:5000/api/status | jq

# Pausar
curl -X POST http://localhost:5000/api/pause

# Reanudar
curl -X POST http://localhost:5000/api/resume

# Reiniciar
curl -X POST http://localhost:5000/api/restart

# Cambiar intervalo
curl -X PUT http://localhost:5000/api/config/interval \
  -H "Content-Type: application/json" \
  -d '{"interval": 5}'
```

## 🐛 Solución de Problemas

### "Port already in use"

```bash
# Usa otro puerto
python web_dashboard.py --port 8080
```

### "Application script not found"

```bash
# Verifica que el script existe en el mismo directorio
# O especifica la ruta correcta
python web_dashboard.py --script ruta/a/tu/app.py
```

### "Dashboard no se actualiza"

1. Recarga la página (F5)
2. Abre la consola (F12) para ver errores
3. Verifica que el servidor está corriendo
4. Intenta otro puerto si hay conflicto

### Ver Logs Detallados

```bash
# Los logs se guardan aquí
cat logs/system.log
```

## 🎓 Entender el Sistema

### ¿Cómo funciona?

```
1. Tu Aplicación (main_app.py)
   ↓
2. Monitor (monitor_deamon.py) vigila cada 2s
   ├→ Si está viva: continúa
   └→ Si falló: reinicia automáticamente
   ↓
3. Panel Web (web_dashboard.py) muestra datos
   ├→ Obtiene métricas via API
   ├→ Actualiza gráficos
   └→ Permite controlar el monitor
   ↓
4. Logs (logs/system.log) registra todo
```

### ¿Por qué esto importa?

- ✅ Tu aplicación **nunca se queda abajo**
- ✅ **Autoreparación automática** sin intervención
- ✅ **Visibilidad total** del estado en tiempo real
- ✅ **Control manual** cuando lo necesites

## 📚 Documentación Completa

Para más detalles, consulta:

- **[WEB_DASHBOARD.md](WEB_DASHBOARD.md)** - Guía completa del panel
- **[AGENTS.md](AGENTS.md)** - Guía técnica para desarrolladores
- **[Readme.md](Readme.md)** - Descripción general del proyecto

## 🎉 ¡Listo!

Ya estás corriendo un **sistema tolerante a fallas** profesional.

Cualquier pregunta, revisa la documentación o abre un issue.

---

**Tips:**

- 💡 Deja el panel abierto para monitoreo 24/7
- 📱 Funciona en móviles (es responsive)
- 🔄 Puedes pausar/reanudar sin perder el proceso
- ⚡ Cambiar intervalo no requiere reiniciar

¡Disfruta! 🚀
