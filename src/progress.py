import json
import os

PROGRESS_FILE = ".progress.json"

def load_progress():
    if not os.path.exists(PROGRESS_FILE):
        return {"completed": []}
    try:
        with open(PROGRESS_FILE, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {"completed": []}

def save_progress(data):
    with open(PROGRESS_FILE, "w") as f:
        json.dump(data, f, indent=4)

def mark_completed(exercise_path):
    # Normalizamos la ruta para guardar siempre el mismo formato
    # Usamos forward slashes para compatibilidad
    normalized_path = exercise_path.replace("\\", "/")
    
    data = load_progress()
    if normalized_path not in data["completed"]:
        data["completed"].append(normalized_path)
        save_progress(data)
        return True
    return False

def is_completed(exercise_path):
    normalized_path = exercise_path.replace("\\", "/")
    data = load_progress()
    return normalized_path in data["completed"]
