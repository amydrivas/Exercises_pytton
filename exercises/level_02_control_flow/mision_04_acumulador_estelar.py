# Misión 4: Sistema de Navegación Estelar
# Dificultad: Avanzada
#
# HISTORIA:
# Para trazar una ruta segura, el computador de navegación debe calcular la energía acumulada
# necesaria para saltar entre una serie de estrellas.
#
# OBJETIVO:
# 1. Define una clase `SistemaNavegacion`.
# 2. Implementa `calcular_energia_salto(self, estrellas)`:
#    - Recibe un número entero `estrellas` (cantidad de saltos).
#    - Calcula la suma acumulativa desde 1 hasta `estrellas`.
#    - PERO, si el número de estrellas es mayor a 10, el sistema se sobrecarga y debe retornar -1.
# 3. Implementa `verificar_ruta(self, estrellas)`:
#    - Si `calcular_energia_salto` retorna -1, devuelve "Ruta Peligrosa".
#    - Si no, devuelve "Ruta Segura: X unidades" (donde X es la energía).
#
# PISTAS:
# - Reutiliza tu lógica de bucles para la suma.
# - Usa `if` para verificar el límite de 10 estrellas.
# - Puedes llamar a un método desde otro usando `self.metodo()`.

class SistemaNavegacion:
    def calcular_energia_salto(self, estrellas):
        # Calcula energía acumulada con límite de seguridad
        pass

    def verificar_ruta(self, estrellas):
        # Verifica si es seguro saltar
        pass
