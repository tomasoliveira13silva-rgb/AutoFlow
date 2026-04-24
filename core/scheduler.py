import threading
import time

from core.runner import run_automation
from core.utils import log_error, log_info

DEFAULT_SCHEDULE = {
    "morning_routine": "08:00",
}


try:
    import schedule
except ModuleNotFoundError:  # pragma: no cover
    schedule = None


def schedule_task(name: str, when: str) -> None:
    """Agenda uma automação diária em um horário específico."""
    if schedule is None:
        raise RuntimeError(
            "A biblioteca 'schedule' não está instalada. Execute 'pip install schedule'."
        )

    log_info(f"Agendando '{name}' para as {when} todos os dias.")
    schedule.every().day.at(when).do(run_automation, name)


def register_default_jobs() -> None:
    if schedule is None:
        raise RuntimeError(
            "A biblioteca 'schedule' não está instalada. Execute 'pip install schedule'."
        )

    for automation_name, schedule_time in DEFAULT_SCHEDULE.items():
        schedule_task(automation_name, schedule_time)


def _run_loop() -> None:
    log_info("Scheduler iniciado. Aguardando tarefas agendadas...")
    while True:
        try:
            schedule.run_pending()
            time.sleep(1)
        except Exception as error:
            log_error(f"Erro no loop do scheduler: {error}")


def start_scheduler() -> threading.Thread:
    """Inicializa o scheduler em uma thread de daemon."""
    register_default_jobs()
    thread = threading.Thread(target=_run_loop, daemon=True, name="AutoFlowScheduler")
    thread.start()
    return thread
