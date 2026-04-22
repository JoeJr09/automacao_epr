import tkinter as tk
from tkinter import filedialog, messagebox
from main import executar
from scraper import iniciar_driver


def selecionar():
    path = filedialog.askopenfilename(
        title="Selecione a planilha",
        filetypes=[("Arquivos Excel", "*.xlsx")]
    )
    if path:
        entry_arquivo.delete(0, tk.END)
        entry_arquivo.insert(0, path)


def abrir_site():
    url = entry_url.get()

    if not url:
        messagebox.showerror("Erro", "Informe a URL do sistema.")
        return

    iniciar_driver(url)


def rodar():
    arquivo = entry_arquivo.get()
    codigo = entry_codigo.get()
    url = entry_url.get()
    data_inicio = entry_data.get()

    if not arquivo or not codigo or not url or not data_inicio:
        messagebox.showerror("Erro", "Preencha todos os campos.")
        return

    config = {
        "arquivo": arquivo,
        "codigo": codigo,
        "url": url,
        "data_inicio": data_inicio
    }

    executar(config)


# ================= UI =================

root = tk.Tk()
root.title("Automação EPR")
root.geometry("500x350")


# ARQUIVO
tk.Label(root, text=" Planilha Excel").pack(pady=(10, 0))
entry_arquivo = tk.Entry(root, width=60)
entry_arquivo.pack()
tk.Button(root, text="Selecionar Arquivo", command=selecionar).pack(pady=5)


# CÓDIGO
tk.Label(root, text=" Código (ex: 9640 ou 9654)").pack(pady=(10, 0))
entry_codigo = tk.Entry(root, width=30)
entry_codigo.pack()


# DATA INICIAL
tk.Label(root, text=" Data da última atualização (dd/mm/yyyy)").pack(pady=(10, 0))
entry_data = tk.Entry(root, width=30)
entry_data.pack()


# URL
tk.Label(root, text=" URL do sistema").pack(pady=(10, 0))
entry_url = tk.Entry(root, width=60)
entry_url.pack()


# BOTÕES
tk.Button(root, text="1️ Abrir site", command=abrir_site, bg="#ddd").pack(pady=10)
tk.Button(root, text="2️ Executar automação", command=rodar, bg="#4CAF50", fg="white").pack()


root.mainloop()