import time


def run() -> None:
    print("[clean_temp] Iniciando limpeza de arquivos temporários...")
    steps = [
        "Removendo arquivos de cache",
        "Limpando pasta temporária",
        "Compactando logs antigos",
        "Verificando espaço disponível",
    ]
    for step in steps:
        print(f"[clean_temp] {step}")
        time.sleep(0.6)
    print("[clean_temp] Limpeza simulada concluída com sucesso.")
