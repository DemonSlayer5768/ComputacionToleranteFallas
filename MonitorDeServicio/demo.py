"""
Demo y Pruebas del Sistema de Monitoreo de Servicios

Este script demuestra el funcionamiento del sistema y ejecuta pruebas básicas.
"""

import subprocess
import time
import sys
import os
from logger import configurar_logger

logger = configurar_logger("DEMO", "demo.log")


def limpiar_pantalla():
    """Limpia la pantalla del terminal."""
    os.system("cls" if os.name == "nt" else "clear")


def titulo(texto):
    """Imprime un título formateado."""
    print("\n" + "=" * 70)
    print(f"  {texto}")
    print("=" * 70)


def subtitulo(texto):
    """Imprime un subtítulo."""
    print(f"\n▶ {texto}")
    print("-" * 70)


def demora(segundos, mensaje="Esperando..."):
    """Espera con mensaje de estado."""
    for i in range(segundos, 0, -1):
        print(f"\r  {mensaje} ({i}s)", end="", flush=True)
        time.sleep(1)
    print("\r" + " " * 50 + "\r", end="", flush=True)


def demo_interactiva():
    """Ejecuta demostración interactiva del sistema."""
    
    limpiar_pantalla()
    titulo("DEMOSTRACIÓN: Monitor de Servicio con Tolerancia a Fallas")
    
    print("""
    Este demo muestra el funcionamiento del sistema:
    
    1️⃣  Monitor inicia el Servicio
    2️⃣  El Servicio ejecuta tareas continuamente
    3️⃣  Ocasionalmente el Servicio falla (simulado)
    4️⃣  Monitor detecta el fallo
    5️⃣  Monitor reinicia automáticamente el Servicio
    
    Presione ENTER para iniciar el demo, o Ctrl+C para cancelar.
    """)
    
    try:
        input("    ▶ Presione ENTER para continuar...")
    except KeyboardInterrupt:
        print("\n\n❌ Demo cancelado")
        return
    
    # Demo 1: Mostrar estado inicial
    subtitulo("1. Estado Inicial del Sistema")
    print("  Verificando archivos disponibles...")
    archivos = ["logger.py", "servicio.py", "monitor.py", "main.py"]
    for archivo in archivos:
        estado = "✓" if os.path.exists(archivo) else "✗"
        print(f"    {estado} {archivo}")
    
    # Demo 2: Mostrar ayuda
    subtitulo("2. Interfaz de Línea de Comandos")
    print("  Comandos disponibles:")
    print("    python main.py --monitor    → Ejecutar monitor")
    print("    python main.py --servicio   → Ejecutar servicio directo")
    print("    python main.py --estado     → Ver estado del sistema")
    
    # Demo 3: Mostrar configuración
    subtitulo("3. Configuración del Sistema")
    print("  Parámetros de tolerancia a fallas:")
    print("    • Intervalo de verificación: 3 segundos")
    print("    • Límite de reintentos: 10 en 60 segundos")
    print("    • Espera antes de reintentar: 5 segundos")
    print("    • Probabilidad de fallo: 5% por iteración del servicio")
    
    # Demo 4: Mostrar ejemplos de logs
    subtitulo("4. Ejemplos de Eventos Registrados")
    print("""
    MONITOR:
      ✓ Servicio iniciado exitosamente - PID: 12345
      ✓ Monitor funcionando - Ciclo #42, PID servicio: 12345
      ⚠️  Fallo detectado - El servicio ha terminado
      🔄 Reiniciando servicio en 5s... Intento #3/10
    
    SERVICIO:
      🚀 Servicio principal iniciado
      ✅ Servicio funcionando normalmente - Iteración 10
      ❌ Fallo simulado: Timeout en base de datos
      ❌ El servicio fallará en 2 segundos...
    """)
    
    # Demo 5: Demostración práctica
    subtitulo("5. Demostración Práctica (30 segundos)")
    print("""
    Se iniciará el Monitor que:
      1. Inicia el Servicio
      2. Lo supervisa durante ~30 segundos
      3. Cuando falle, lo reinicia automáticamente
      4. Muestra todos los eventos en tiempo real
    
    Se mostrará en la consola con logs detallados.
    Presione Ctrl+C para detener.
    """)
    
    print("  Iniciando monitor en 3 segundos...")
    demora(3, "Iniciando")
    
    print("\n  🚀 Iniciando Monitor...\n")
    
    try:
        # Ejecutar monitor con timeout (30 segundos)
        proceso = subprocess.Popen(
            [sys.executable, "monitor.py"],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True
        )
        
        # Mostrar salida por 30 segundos
        inicio = time.time()
        while time.time() - inicio < 30:
            try:
                linea = proceso.stdout.readline()
                if linea:
                    print(f"    {linea.rstrip()}")
            except:
                break
            
            if proceso.poll() is not None:  # Proceso terminó
                break
        
        # Detener el proceso
        if proceso.poll() is None:
            print("\n  ⏹️  Deteniendo Monitor...")
            proceso.terminate()
            try:
                proceso.wait(timeout=3)
            except subprocess.TimeoutExpired:
                proceso.kill()
    
    except KeyboardInterrupt:
        print("\n  ⏹️  Demo interrumpido por usuario")
    except Exception as e:
        print(f"\n  ❌ Error: {e}")
    
    # Demo 6: Resultados
    subtitulo("6. Análisis de Resultados")
    print("  Revise los archivos de log para más detalles:")
    print("    • logs/monitor_*.log      → Log del monitor")
    print("    • logs/servicio_*.log     → Log del servicio")
    print("    • logs/demo_*.log         → Log de este script")
    print("\n  Ejecute: python main.py --estado")
    
    titulo("Demo Completada ✓")
    print("\n  Para más información, consulte README.md\n")


def modo_interactivo():
    """Menú interactivo."""
    while True:
        limpiar_pantalla()
        titulo("Monitor de Servicio - Menú Interactivo")
        
        print("""
  1. Ver demostración completa
  2. Ejecutar monitor
  3. Ejecutar servicio directo
  4. Ver estado del sistema
  5. Ver logs recientes
  6. Limpiar logs antiguos
  7. Salir
        """)
        
        opcion = input("  Seleccione una opción (1-7): ").strip()
        
        if opcion == "1":
            demo_interactiva()
        elif opcion == "2":
            print("\n  🚀 Iniciando Monitor (Ctrl+C para detener)...\n")
            subprocess.run([sys.executable, "monitor.py"])
        elif opcion == "3":
            print("\n  🚀 Iniciando Servicio (Ctrl+C para detener)...\n")
            subprocess.run([sys.executable, "servicio.py"])
        elif opcion == "4":
            subprocess.run([sys.executable, "main.py", "--estado"])
        elif opcion == "5":
            print("\n  📄 Últimos logs:\n")
            os.system("python main.py --estado")
        elif opcion == "6":
            if os.path.exists("logs"):
                import shutil
                shutil.rmtree("logs")
                print("\n  ✓ Logs eliminados\n")
            input("  Presione ENTER para continuar...")
        elif opcion == "7":
            print("\n  ¡Hasta luego!\n")
            break
        else:
            print("\n  ❌ Opción inválida")
            input("  Presione ENTER para continuar...")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        # Modo demostración automática
        demo_interactiva()
    else:
        # Menú interactivo
        try:
            modo_interactivo()
        except KeyboardInterrupt:
            print("\n\n⏹️  Programa interrumpido\n")
            sys.exit(0)
