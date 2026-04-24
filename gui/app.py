import tkinter as tk
from tkinter import messagebox

from core.runner import list_automations, run_automation
from core.utils import log_info


class AutoFlowApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("AutoFlow")
        self.geometry("420x360")
        self.resizable(False, False)
        self.rowconfigure(0, weight=1)
        self.columnconfigure(0, weight=1)

        self.frame = tk.Frame(self, padx=16, pady=16)
        self.frame.grid(sticky="nsew")

        self.header = tk.Label(self.frame, text="AutoFlow", font=("Arial", 18, "bold"))
        self.header.grid(row=0, column=0, columnspan=2, pady=(0, 12), sticky="w")

        self.list_box = tk.Listbox(self.frame, width=40, height=10)
        self.list_box.grid(row=1, column=0, columnspan=2, sticky="nsew")

        self.run_button = tk.Button(self.frame, text="Executar", command=self.run_selected)
        self.run_button.grid(row=2, column=0, pady=12, sticky="ew")

        self.refresh_button = tk.Button(self.frame, text="Atualizar lista", command=self.refresh)
        self.refresh_button.grid(row=2, column=1, pady=12, sticky="ew")

        self.status_label = tk.Label(self.frame, text="Pronto para rodar automações", anchor="w")
        self.status_label.grid(row=3, column=0, columnspan=2, sticky="ew")

        self.refresh()

    def refresh(self) -> None:
        self.list_box.delete(0, tk.END)
        automations = list_automations()
        for automation in automations:
            self.list_box.insert(tk.END, automation)
        self.status_label.config(text=f"{len(automations)} automação(ões) disponíveis")
        log_info("Lista de automações atualizada pela GUI.")

    def run_selected(self) -> None:
        selection = self.list_box.curselection()
        if not selection:
            messagebox.showwarning("AutoFlow", "Selecione uma automação para executar.")
            return

        automation_name = self.list_box.get(selection[0])
        self.status_label.config(text=f"Executando: {automation_name}")
        success = run_automation(automation_name)
        if success:
            messagebox.showinfo("AutoFlow", f"Automação '{automation_name}' concluída.")
            self.status_label.config(text=f"Última execução: {automation_name}")
        else:
            messagebox.showerror("AutoFlow", f"Falha ao executar '{automation_name}'.")
            self.status_label.config(text="Erro ao executar automação")
