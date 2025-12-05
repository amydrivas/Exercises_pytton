import subprocess
import os
import sys
from src.progress import mark_completed

def run_check(exercise_path):
    """
    Ejecuta los tests asociados a un ejercicio.
    Asume que el test se llama test_<nombre_ejercicio>.py y está en la misma carpeta.
    """
    if not os.path.exists(exercise_path):
        print(f"Error: El archivo {exercise_path} no existe.")
        return False

    directory = os.path.dirname(exercise_path)
    filename = os.path.basename(exercise_path)
    test_filename = f"test_{filename}"
    test_path = os.path.join(directory, test_filename)

    if not os.path.exists(test_path):
        print(f"Error: No se encontró el archivo de test {test_path}")
        return False

    print(f"Ejecutando pruebas para {filename}...")
    
    # Ejecutamos pytest capturando la salida
    result = subprocess.run(
        [sys.executable, "-m", "pytest", test_path, "-v"],
        capture_output=False  # Dejamos que el usuario vea la salida de pytest
    )

    if result.returncode == 0:
        mark_completed(exercise_path)
        return True
    else:
        return False

