"""
Punto de Entrada para el Sistema de Monitoreo de Servicios

Este script proporciona una interfaz de línea de comandos para iniciar
el monitor o el servicio de forma independiente.
"""

import sys
import os
import argparse
import subprocess
import time
from logger import configurar_logger

# Configurar logger
logger = configurar_logger("MAIN", "main.log")


def ejecutar_servicio_directo():
    """Ejecuta el servicio de forma directa."""
    logger.info("Ejecutando servicio en modo directo...")
    try:
        import servicio
        servicio.ejecutar_servicio()
    except ImportError:
        logger.error("No se puede importar el módulo servicio.py")
        sys.exit(1)


def ejecutar_monitor():
    """Ejecuta el monitor."""
    logger.info("Ejecutando monitor...")
    try:
        import monitor
        monitor.ejecutar_monitor()
    except ImportError:
        logger.error("No se puede importar el módulo monitor.py")
        sys.exit(1)


def mostrar_estado():
    """Muestra información sobre el estado del sistema."""
    print("\n" + "=" * 60)
    print("Estado del Sistema de Monitoreo")
    print("=" * 60)
    
    # Verificar si existen logs
    directorio_logs = "logs"
    if os.path.exists(directorio_logs):
        archivos_log = os.listdir(directorio_logs)
        print(f"\n📁 Archivos de log encontrados ({len(archivos_log)}):")
        for archivo in sorted(archivos_log)[-5:]:  # Últimos 5
            ruta = os.path.join(directorio_logs, archivo)
            tamaño = os.path.getsize(ruta) / 1024  # Convertir a KB
            print(f"   - {archivo} ({tamaño:.1f} KB)")
    else:
        print("\n❌ No se han generado logs aún")
    
    # Información de módulos
    print("\n📦 Módulos disponibles:")
    modulos = ["servicio.py", "monitor.py", "logger.py"]
    for modulo in modulos:
        if os.path.exists(modulo):
            tamaño = os.path.getsize(modulo)
            print(f"   ✓ {modulo} ({tamaño} bytes)")
        else:
            print(f"   ✗ {modulo} (no encontrado)")
    
    print("\n" + "=" * 60 + "\n")


def main():
    """Función principal."""
    parser = argparse.ArgumentParser(
        description="Sistema de Monitoreo de Servicios con Tolerancia a Fallas",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos de uso:
  python main.py --monitor          # Ejecutar monitor
  python main.py --servicio         # Ejecutar servicio directamente
  python main.py --estado           # Ver estado del sistema
  python main.py --help             # Mostrar esta ayuda
        """
    )
    
    parser.add_argument(
        "--monitor",
        action="store_true",
        help="Ejecutar el monitor de servicios"
    )
    parser.add_argument(
        "--servicio",
        action="store_true",
        help="Ejecutar el servicio principal directamente"
    )
    parser.add_argument(
        "--estado",
        action="store_true",
        help="Mostrar el estado del sistema"
    )
    
    args = parser.parse_args()
    
    # Si no hay argumentos, mostrar ayuda
    if not any([args.monitor, args.servicio, args.estado]):
        parser.print_help()
        return
    
    try:
        if args.monitor:
            ejecutar_monitor()
        elif args.servicio:
            ejecutar_servicio_directo()
        elif args.estado:
            mostrar_estado()
    except KeyboardInterrupt:
        logger.info("\n\n⏹️  Programa interrumpido por el usuario")
        print("\n⏹️  Programa interrumpido por el usuario")
    except Exception as e:
        logger.error(f"Error fatal: {str(e)}")
        print(f"\n❌ Error fatal: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
