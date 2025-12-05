import subprocess
import sys

def run_git_command(args):
    try:
        result = subprocess.run(
            ["git"] + args,
            check=True,
            capture_output=True,
            text=True
        )
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        print(f"Error ejecutando git {' '.join(args)}: {e.stderr}")
        return None
    except FileNotFoundError:
        print("Error: Git no está instalado o no está en el PATH.")
        return None

def sync_github():
    print("Iniciando sincronización con GitHub...")
    
    # 1. Verificar estado
    status = run_git_command(["status", "--porcelain"])
    if status is None:
        return

    if not status:
        print("No hay cambios para sincronizar.")
        # Intentamos push por si acaso hay commits locales no subidos
        print("Verificando si hay commits pendientes de subir...")
        run_git_command(["push"])
        return

    print("Cambios detectados.")
    
    # 2. Add all
    print("Añadiendo archivos...")
    if run_git_command(["add", "."]) is None:
        return

    # 3. Commit
    print("Guardando cambios (commit)...")
    if run_git_command(["commit", "-m", "Progreso automático: Actualización de ejercicios"]) is None:
        return

    # 4. Push
    print("Subiendo a GitHub (push)...")
    if run_git_command(["push"]) is None:
        print("Error al subir. Verifica tu conexión y configuración de remoto.")
    else:
        print("¡Sincronización completada con éxito!")

