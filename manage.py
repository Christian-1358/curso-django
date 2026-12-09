#!/usr/bin/env python3
"""Django's command-line utility for administrative tasks."""
import os
import sys
import threading


def interactive_commands():
    while True:
        key = input()

        if key == "h":
            print("""
Comandos disponíveis:
h - Ajuda
c - Limpar terminal
q - Sair
""")

        elif key == "c":
            os.system("clear")

        elif key == "q":
            print("Encerrando...")
            os._exit(0)
            

    
def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'project.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
