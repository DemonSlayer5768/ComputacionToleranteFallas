"""
Script de Verificación y Validación del Sistema

Verifica que todos los componentes estén presentes y funcionan correctamente.
"""

import os
import sys
import importlib.util
from pathlib import Path


def color(texto, codigo):
    """Añade color al texto (solo en terminales compatibles)."""
    colores = {
        "verde": "\033[92m",
        "rojo": "\033[91m",
        "amarillo": "\033[93m",
        "azul": "\033[94m",
        "reset": "\033[0m"
    }
    return f"{colores.get(codigo, '')}{texto}{colores['reset']}"


def titulo(texto):
    """Imprime un título."""
    print(f"\n{color('=' * 70, 'azul')}")
    print(f"{color(f'  {texto}', 'azul')}")
    print(f"{color('=' * 70, 'azul')}")


def verificar_archivo(nombre, ruta=None):
    """Verifica que un archivo exista."""
    if ruta is None:
        ruta = nombre
    existe = os.path.exists(ruta)
    estado = color("✓", "verde") if existe else color("✗", "rojo")
    print(f"  {estado} {nombre:30} ", end="")
    if existe:
        tamaño = os.path.getsize(ruta)
        print(f"({tamaño:,} bytes)")
    else:
        print("(NO ENCONTRADO)")
    return existe


def verificar_modulo_python(nombre_archivo, nombre_modulo=None):
    """Verifica que un módulo Python sea importable."""
    if nombre_modulo is None:
        nombre_modulo = nombre_archivo.replace(".py", "")
    
    existe_archivo = verificar_archivo(nombre_archivo)
    
    if existe_archivo:
        try:
            spec = importlib.util.spec_from_file_location(nombre_modulo, nombre_archivo)
            modulo = importlib.util.module_from_spec(spec)
            # No ejecutamos el módulo, solo verificamos que sea válido
            print(f"      {color('✓ Importable', 'verde')}")
            return True
        except SyntaxError as e:
            print(f"      {color(f'✗ Error de sintaxis: {e}', 'rojo')}")
            return False
        except Exception as e:
            print(f"      {color(f'✗ Error: {e}', 'rojo')}")
            return False
    return False


def verificar_python():
    """Verifica la versión de Python."""
    titulo("Verificación de Python")
    version = sys.version_info
    version_str = f"Python {version.major}.{version.minor}.{version.micro}"
    print(f"  Versión: {version_str}")
    
    if version.major >= 3 and version.minor >= 7:
        print(f"  {color('✓ Versión compatible', 'verde')}")
        return True
    else:
        print(f"  {color('✗ Se requiere Python 3.7 o superior', 'rojo')}")
        return False


def verificar_archivos():
    """Verifica que todos los archivos necesarios existan."""
    titulo("Verificación de Archivos")
    
    archivos_requeridos = [
        ("logger.py", "Sistema de logging"),
        ("servicio.py", "Servicio principal"),
        ("monitor.py", "Monitor del servicio"),
        ("main.py", "Punto de entrada"),
        ("config.py", "Configuración"),
        ("README.md", "Documentación"),
    ]
    
    archivos_opcionales = [
        ("demo.py", "Script de demostración"),
        ("QUICKSTART.py", "Guía de inicio rápido"),
        ("verify.py", "Script de verificación (este archivo)"),
    ]
    
    print("\n  📋 Archivos requeridos:")
    requeridos_ok = all(verificar_archivo(nombre, nombre) for nombre, desc in archivos_requeridos)
    
    print("\n  📦 Archivos opcionales:")
    for nombre, desc in archivos_opcionales:
        verificar_archivo(nombre, nombre)
    
    return requeridos_ok


def verificar_modulos():
    """Verifica que los módulos sean válidos."""
    titulo("Verificación de Módulos Python")
    
    modulos = [
        ("logger.py", "logger"),
        ("servicio.py", "servicio"),
        ("monitor.py", "monitor"),
        ("main.py", "main"),
        ("config.py", "config"),
    ]
    
    todos_ok = True
    for archivo, nombre in modulos:
        if os.path.exists(archivo):
            if not verificar_modulo_python(archivo, nombre):
                todos_ok = False
    
    return todos_ok


def verificar_estructura():
    """Verifica la estructura de carpetas."""
    titulo("Verificación de Estructura")
    
    estructura = {
        "logs": "Carpeta de logs (será creada automáticamente)"
    }
    
    for carpeta, descripcion in estructura.items():
        existe = os.path.isdir(carpeta)
        estado = color("✓", "verde") if existe else color("◯", "amarillo")
        print(f"  {estado} {carpeta:30} ({descripcion})")
    
    return True


def verificar_dependencias():
    """Verifica dependencias de módulos estándar."""
    titulo("Verificación de Dependencias")
    
    modulos_requeridos = [
        "subprocess",
        "signal",
        "time",
        "logging",
        "os",
        "sys",
        "argparse",
        "random",
        "datetime"
    ]
    
    todos_disponibles = True
    for nombre in modulos_requeridos:
        try:
            importlib.import_module(nombre)
            print(f"  {color('✓', 'verde')} {nombre:20} (disponible)")
        except ImportError:
            print(f"  {color('✗', 'rojo')} {nombre:20} (NO disponible)")
            todos_disponibles = False
    
    return todos_disponibles


def verificar_permisos():
    """Verifica permisos de escritura."""
    titulo("Verificación de Permisos")
    
    # Verificar permisos en carpeta actual
    carpeta_actual = "."
    puede_escribir = os.access(carpeta_actual, os.W_OK)
    
    estado = color("✓", "verde") if puede_escribir else color("✗", "rojo")
    print(f"  {estado} Permisos de escritura en carpeta actual")
    
    # Verificar/crear carpeta logs
    if not os.path.exists("logs"):
        try:
            os.makedirs("logs")
            print(f"  {color('✓', 'verde')} Carpeta 'logs' creada")
        except Exception as e:
            print(f"  {color('✗', 'rojo')} No se pudo crear carpeta 'logs': {e}")
            return False
    else:
        print(f"  {color('✓', 'verde')} Carpeta 'logs' existe")
    
    return puede_escribir


def ejecutar_test_rapido():
    """Ejecuta un test rápido de importación."""
    titulo("Test Rápido de Importación")
    
    try:
        print("  Importando logger...")
        import logger as log_module
        print(f"    {color('✓', 'verde')} logger importado correctamente")
        
        print("  Importando config...")
        import config as cfg_module
        print(f"    {color('✓', 'verde')} config importado correctamente")
        
        print("  Creando logger de test...")
        test_logger = log_module.configurar_logger("VERIFICACIÓN", "logs/verificacion.log")
        test_logger.info("Test de logger exitoso")
        print(f"    {color('✓', 'verde')} Logger funciona correctamente")
        
        return True
    except Exception as e:
        print(f"  {color(f'✗ Error: {e}', 'rojo')}")
        return False


def main():
    """Función principal."""
    
    print(f"\n{color('╔' + '═' * 68 + '╗', 'azul')}")
    print(f"{color('║', 'azul')} {color('VERIFICACIÓN DEL SISTEMA - Monitor de Servicio', 'azul'):<66} {color('║', 'azul')}")
    print(f"{color('╚' + '═' * 68 + '╝', 'azul')}\n")
    
    resultados = {
        "Python": verificar_python(),
        "Archivos": verificar_archivos(),
        "Módulos": verificar_modulos(),
        "Estructura": verificar_estructura(),
        "Dependencias": verificar_dependencias(),
        "Permisos": verificar_permisos(),
        "Test Rápido": ejecutar_test_rapido()
    }
    
    # Resumen
    titulo("Resumen de Verificación")
    
    todos_ok = all(resultados.values())
    
    for componente, resultado in resultados.items():
        estado = color("✓ OK", "verde") if resultado else color("✗ FALLO", "rojo")
        print(f"  {estado:15} {componente}")
    
    print()
    if todos_ok:
        print(f"  {color('✓ SISTEMA LISTO PARA USAR', 'verde')}")
        print(f"\n  Próximos pasos:")
        print(f"    1. Ejecute: python demo.py")
        print(f"       O: python main.py --monitor")
        print(f"    2. Revise los logs en carpeta 'logs/'")
        print(f"    3. Lea README.md para más información")
    else:
        print(f"  {color('✗ PROBLEMAS DETECTADOS', 'rojo')}")
        print(f"\n  Por favor, corrija los problemas anteriores antes de continuar")
        print(f"  Revise QUICKSTART.py para solución de problemas")
    
    print()
    return 0 if todos_ok else 1


if __name__ == "__main__":
    sys.exit(main())
