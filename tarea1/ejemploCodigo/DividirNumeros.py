def dividir_numeros(a, b):
    try:
        resultado = a / b
        print("Resultado:", resultado)
    except ZeroDivisionError:
        print("Error: No se puede dividir entre cero.")
    except TypeError:
        print("Error: Debes ingresar números válidos.")
    finally:
        print("Operación finalizada.")

# Pruebas
dividir_numeros(10, 2)     # Caso correcto
dividir_numeros(10, 0)     # Error división entre cero
dividir_numeros(10, "a")   # Error de tipo