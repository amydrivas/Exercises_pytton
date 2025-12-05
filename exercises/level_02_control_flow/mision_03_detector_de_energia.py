# Misión 3: Detector de Energía Avanzado
# Dificultad: Intermedia
#
# HISTORIA:
# El sistema de energía de la nave es inestable. Necesitamos un analizador que no solo
# detecte energía positiva, sino que filtre lecturas erróneas de múltiples sensores.
#
# OBJETIVO:
# 1. Define una clase `AnalizadorDeEnergia`.
# 2. Implementa `analizar_sensores(self, lecturas)`:
#    - Recibe una lista de números (lecturas de sensores).
#    - Debe retornar una NUEVA lista que contenga solo los valores positivos (> 0).
#    - Si no hay lecturas válidas, retorna una lista vacía.
# 3. Implementa `promedio_energia(self, lecturas)`:
#    - Usa la lógica anterior para filtrar.
#    - Retorna el promedio de las lecturas válidas.
#    - Si no hay válidas, retorna 0.
#
# PISTAS:
# - Las listas se recorren con `for x in lista:`.
# - Puedes crear una lista vacía `validos = []` y agregar con `validos.append(x)`.
# - El promedio es la suma dividido por la cantidad.

class AnalizadorDeEnergia:
    def analizar_sensores(self, lecturas):
        # Filtra y retorna solo lecturas positivas
        pass

    def promedio_energia(self, lecturas):
        # Calcula el promedio de energía real
        pass
