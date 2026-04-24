import subprocess
import webbrowser


def run() -> None:
    print("[open_discord] Abrindo o Discord...")
    commands = ["discord", "discord.desktop"]
    for command in commands:
        try:
            subprocess.Popen([command])
            print("[open_discord] Discord iniciado pelo comando:", command)
            return
        except Exception:
            continue

    print("[open_discord] Não foi possível iniciar o aplicativo nativo. Abrindo a versão web...")
    webbrowser.open("https://discord.com/app")
