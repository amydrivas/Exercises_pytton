from flask import Flask, render_template
import os
from src.progress import load_progress, is_completed

app = Flask(__name__)

EXERCISES_DIR = "exercises"

def get_exercises():
    levels = {}
    if not os.path.exists(EXERCISES_DIR):
        return levels

    for root, dirs, files in os.walk(EXERCISES_DIR):
        level_name = os.path.basename(root)
        if not level_name.startswith("level_"):
            continue
        
        exercises = []
        for file in files:
            if file.startswith("mision") and file.endswith(".py"):
                full_path = os.path.join(root, file)
                rel_path = os.path.relpath(full_path, os.getcwd())
                
                # Leer dificultad del archivo
                difficulty = "Desconocida"
                try:
                    with open(full_path, "r", encoding="utf-8") as f:
                        content = f.read()
                        for line in content.splitlines():
                            if line.startswith("# Dificultad:"):
                                difficulty = line.split(":")[1].strip()
                                break
                except Exception:
                    pass

                exercises.append({
                    "name": file.replace(".py", "").replace("_", " ").title(),
                    "filename": file,
                    "path": rel_path,
                    "completed": is_completed(rel_path),
                    "difficulty": difficulty
                })
        
        if exercises:
            levels[level_name] = sorted(exercises, key=lambda x: x["filename"])
    
    # Ordenar niveles por nombre
    return dict(sorted(levels.items()))

@app.route("/")
def index():
    levels = get_exercises()
    
    # Calcular estadísticas
    total_exercises = sum(len(exs) for exs in levels.values())
    completed_exercises = sum(1 for exs in levels.values() for ex in exs if ex["completed"])
    progress_percent = int((completed_exercises / total_exercises * 100)) if total_exercises > 0 else 0
    
    return render_template("dashboard.html", 
                         levels=levels, 
                         progress=progress_percent,
                         total=total_exercises,
                         completed=completed_exercises)

def start_dashboard():
    print("Abriendo dashboard en http://127.0.0.1:5000")
    # Abrir navegador automáticamente
    import webbrowser
    webbrowser.open("http://127.0.0.1:5000")
    app.run(debug=True, use_reloader=False)

