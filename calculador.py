"""Calculadora simple en Python."""

def calcular(operacion, a, b):
    """Calculadora simple con operaciones de suma, resta y multiplicación."""
    if operacion == 'sumar':
        return sumar(a, b)
    elif operacion == 'restar':
        return restar(a, b)
    elif operacion == 'multiplicar':
        return multiplicar(a, b)
    else:
        raise ValueError("Operación no válida")

def sumar(a, b):
    """Operación de suma."""
    return a + b

def restar(a, b):
    """Operación de resta."""
    return a - b

def multiplicar(a, b):
    """Operación de multiplicación."""
    return a * b
