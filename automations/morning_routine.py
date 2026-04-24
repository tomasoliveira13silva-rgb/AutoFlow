import importlib
import time


def run() -> None:
    print("[morning_routine] Iniciando rotina matinal...")
    steps = ["open_browser", "clean_temp", "organize_downloads"]

    for automation_name in steps:
        try:
            module = importlib.import_module(f"automations.{automation_name}")
            module.run()
            time.sleep(1)
        except Exception as error:
            print(f"[morning_routine] Erro ao executar {automation_name}: {error}")

    print("[morning_routine] Rotina matinal concluída.")
