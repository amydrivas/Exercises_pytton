import sys
import os
import argparse
from src.checker import run_check
from src.git_helper import sync_github
from src.web.app import start_dashboard

def main():
    parser = argparse.ArgumentParser(description="Python Learning Path Manager")
    subparsers = parser.add_subparsers(dest="command", help="Comandos disponibles")

    # Comando: dashboard
    parser_dashboard = subparsers.add_parser("dashboard", help="Abrir el panel visual web")

    # Comando: check
    parser_check = subparsers.add_parser("check", help="Verificar un ejercicio")
    parser_check.add_argument("file", help="Ruta al archivo del ejercicio")

    # Comando: sync
    parser_sync = subparsers.add_parser("sync", help="Sincronizar con GitHub")

    args = parser.parse_args()

    if args.command == "dashboard":
        print("Iniciando dashboard...")
        start_dashboard()
    elif args.command == "check":
        print(f"Verificando {args.file}...")
        success = run_check(args.file)
        if success:
            print("¡Felicidades! Ejercicio completado.")
        else:
            print("Sigue intentando. Revisa los errores arriba.")
    elif args.command == "sync":
        sync_github()
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
