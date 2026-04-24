import importlib.util
import os
import sys
import traceback
from pathlib import Path

from core.utils import get_project_root, log_error, log_info

AUTOMATIONS_FOLDER = os.path.join(get_project_root(), "automations")


def _get_automation_path(name: str) -> str:
    return os.path.join(AUTOMATIONS_FOLDER, f"{name}.py")


def list_automations() -> list[str]:
    """Retorna os nomes das automações disponíveis."""
    if not os.path.isdir(AUTOMATIONS_FOLDER):
        log_error(f"Pasta de automações não encontrada: {AUTOMATIONS_FOLDER}")
        return []

    automations = []
    for filename in sorted(os.listdir(AUTOMATIONS_FOLDER)):
        if filename.endswith(".py") and not filename.startswith("__"):
            automations.append(filename[:-3])
    return automations


def _load_automation_module(name: str):
    path = _get_automation_path(name)
    if not os.path.isfile(path):
        raise FileNotFoundError(f"Automação não encontrada: {name}")

    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Não foi possível carregar o módulo da automação: {name}")

    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def run_automation(name: str) -> bool:
    """Executa a automação escolhida pelo usuário."""
    log_info(f"Solicitado execução da automação: {name}")
    try:
        module = _load_automation_module(name)
        if not hasattr(module, "run"):
            raise AttributeError("A automação deve definir a função run().")

        module.run()
        log_info(f"Automação '{name}' executada com sucesso.")
        return True
    except Exception as error:
        log_error(f"Falha ao executar '{name}': {error}")
        traceback.print_exc()
        return False
