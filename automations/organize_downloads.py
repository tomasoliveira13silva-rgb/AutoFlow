import time


def run() -> None:
    print("[organize_downloads] Organizando arquivos da pasta Downloads...")
    categories = ["Documentos", "Imagens", "Compressados", "Vídeos", "Outros"]
    for category in categories:
        print(f"[organize_downloads] Movendo arquivos para {category}...")
        time.sleep(0.5)
    print("[organize_downloads] Organização simulada concluída.")
