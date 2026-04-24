import os
from pathlib import Path


def get_project_root() -> Path:
    """Retorna o caminho absoluto da raiz do projeto."""
    return Path(__file__).resolve().parent.parent


def log_info(message: str) -> None:
    print(f"[AutoFlow] {message}")


def log_error(message: str) -> None:
    print(f"[AutoFlow] ERROR: {message}")
