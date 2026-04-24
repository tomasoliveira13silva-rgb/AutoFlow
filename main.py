#!/usr/bin/env python3
"""AutoFlow CLI entrypoint."""

import sys

from core.runner import list_automations, run_automation


CLI_HELP = """AutoFlow - automação pessoal

Comandos:
  list            lista automações disponíveis
  run <nome>      executa automação
  schedule        inicia o scheduler diário
  gui             abre interface gráfica
  help            mostra esta ajuda
  exit            sai do AutoFlow
"""


def run_command(command: str, args: list[str]) -> None:
    if command == "list":
        automations = list_automations()
        if automations:
            print("Automação(ões) disponíveis:")
            for automation in automations:
                print(f"  - {automation}")
        else:
            print("Nenhuma automação encontrada.")

    elif command == "run":
        if not args:
            print("Uso: run <nome>")
            return
        name = args[0]
        run_automation(name)

    elif command == "schedule":
        try:
            from core.scheduler import start_scheduler

            thread = start_scheduler()
            print("Scheduler iniciado. Pressione Ctrl+C para parar.")
            try:
                thread.join()
            except KeyboardInterrupt:
                print("Scheduler interrompido pelo usuário.")
        except Exception as error:
            print(f"Falha ao iniciar o scheduler: {error}")

    elif command == "gui":
        try:
            from gui.app import AutoFlowApp

            app = AutoFlowApp()
            app.mainloop()
        except Exception as error:
            print(f"Falha ao iniciar GUI: {error}")

    elif command in {"help", "-h", "--help"}:
        print(CLI_HELP)

    else:
        print(f"Comando desconhecido: {command}")
        print(CLI_HELP)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        run_command(sys.argv[1].lower(), sys.argv[2:])
    else:
        print(CLI_HELP)
        while True:
            try:
                text = input("AutoFlow> ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\nSaindo do AutoFlow.")
                break

            if not text:
                continue

            parts = text.split()
            command = parts[0].lower()
            args = parts[1:]
            if command == "exit":
                print("Saindo do AutoFlow.")
                break
            run_command(command, args)
