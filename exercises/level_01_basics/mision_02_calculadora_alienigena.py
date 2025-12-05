# Misión 2: La Calculadora Alienígena
# Dificultad: Intermedia
#
# HISTORIA:
# El artefacto alienígena es más complejo de lo que pensábamos. No es solo una calculadora simple,
# es un ordenador de navegación. Para activarlo, necesitamos implementar una CLASE llamada `CalculadoraAlien`.
#
# Esta calculadora debe ser capaz de realizar operaciones básicas y recordar el último resultado.
#
# OBJETIVO:
# 1. Define una clase `CalculadoraAlien`.
# 2. Implementa un método `__init__` que inicialice un atributo `memoria` en 0.
# 3. Implementa un método `sumar(self, a, b)` que retorne la suma y guarde el resultado en `memoria`.
# 4. Implementa un método `restar(self, a, b)` que retorne la resta y guarde el resultado en `memoria`.
# 5. Implementa un método `obtener_memoria(self)` que devuelva el valor actual de `memoria`.
#
# PISTAS:
# - Las clases se definen con `class NombreClase:`.
# - Los métodos de instancia siempre llevan `self` como primer argumento.
# - Para guardar algo en la instancia, usa `self.variable = valor`.

class CalculadoraAlien:
    def __init__(self):
        # Inicializa la memoria aquí
        pass

    def sumar(self, a, b):
        # Suma a y b, guarda en memoria y retorna el resultado
        pass

    def restar(self, a, b):
        # Resta b de a, guarda en memoria y retorna el resultado
        pass

    def obtener_memoria(self):
        # Retorna el valor guardado en memoria
        pass
