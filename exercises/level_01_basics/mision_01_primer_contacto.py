# Misión 1: Primer Contacto
# Dificultad: Básica
#
# HISTORIA:
# El comunicador universal es un dispositivo sofisticado. No basta con encenderlo;
# debes configurarlo correctamente para establecer contacto con los habitantes de Pythonia.
#
# OBJETIVO:
# 1. Define una clase `Comunicador`.
# 2. Implementa `__init__(self)`: Debe inicializar un atributo `canal` en None.
# 3. Implementa `sintonizar(self, frecuencia)`: Guarda la frecuencia en `canal`.
# 4. Implementa `enviar_mensaje(self, mensaje)`:
#    - Si el canal es None, retorna "Error: Sin señal".
#    - Si hay canal, retorna "[Canal X]: MENSAJE" (donde X es el canal y MENSAJE es el texto).
#
# PISTAS:
# - Recuerda usar `self.canal` para guardar el estado.
# - Usa f-strings para formatear el mensaje: f"[Canal {self.canal}]: {mensaje}"

class Comunicador:
    def __init__(self):
        # Inicializa el hardware
        pass

    def sintonizar(self, frecuencia):
        # Ajusta la frecuencia
        pass

    def enviar_mensaje(self, mensaje):
        # Transmite el mensaje si hay señal
        pass
