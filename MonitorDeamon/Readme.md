# Sistema Tolerante a Fallas con Demonio Monitor

## 📋 Descripción del Problema

Las aplicaciones críticas (servidores, sistemas embebidos, procesos de negocio) **NO PUEDEN DETENERSE**. Si fallan, deben reiniciarse automáticamente para mantener el servicio disponible.

**Ejemplo real**: Un servidor web que procesa pagos. Si el proceso se cae, no podemos esperar que un humano lo reinicie manualmente.

## 🎯 Solución Implementada

**Patrón Supervisor/Worker**:

- **Demonio Monitor** (Supervisor): Proceso en segundo plano que vigila constantemente
- **Aplicación Principal** (Worker): Servicio crítico que puede fallar
- **Panel Web** (Dashboard): Interfaz en tiempo real para monitoreo y control

Cuando la aplicación falla, el monitor la reinicia automáticamente en segundos.

## ✨ Características Principales

### 🖥️ Panel Web Interactivo

- **Dashboard en tiempo real** con actualización automática cada 2 segundos
- **Métricas en vivo**: CPU, memoria, threads, reinicios, uptime
- **Gráficos de tendencias**: Historial de CPU y memoria
- **Controles intuitivos**: Pausar, reanudar, reiniciar manual
- **Logs en vivo**: Eventos y cambios de estado en tiempo real
- **Interfaz moderna**: Diseño dark-mode con gradientes y animaciones

### 🔍 Monitoreo Automático

- Detección instantánea de fallos
- Reinicio automático en segundos
- Contador de reinicios
- Logs detallados de todos los eventos
- Información del proceso (PID, threads, recursos)

### 🎮 Controles Flexibles

- Pausar/reanudar monitoreo sin afectar el proceso
- Reiniciar proceso manualmente
- Cambiar intervalo de verificación (1-60 segundos)
- API REST para integración

## Arquitectura del Sistema
