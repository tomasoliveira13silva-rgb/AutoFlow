import webbrowser


def run() -> None:
    print("[open_browser] Abrindo navegador padrão...")
    webbrowser.open("https://www.google.com")
    print("[open_browser] Navegador aberto com sucesso.")
