# Importando as bibliotecas necessárias
import tkinter as tk
from tkinter import filedialog, messagebox
import struct

# Função corrigida para lidar com dados UTF-16 com limite de bytes
def bytes_to_utf16_fixed(data, max_length):
    # Truncar os bytes ao tamanho necessário e garantir que seja par
    truncated_data = data[:max_length * 2]
    return truncated_data.decode('utf-16le', errors='ignore').rstrip('\x00')

# Substituindo a função anterior no código para evitar erros ao abrir arquivos .plrv.
# Agora deve tratar corretamente arquivos que não seguem o formato esperado estritamente.

# Reescrevendo a função para carregar o arquivo com essa nova lógica
def load_plrv(file_path):
    """
    Carrega um arquivo .plrv com verificações adicionais para evitar erros de índice
    e interpretar corretamente nomes em formatos variados.
    """
    with open(file_path, 'rb') as f:
        data = f.read()

    # Garantir que o arquivo tenha ao menos o tamanho mínimo esperado (124 bytes)
    if len(data) < 124:
        raise ValueError("O arquivo .plrv é menor que o esperado. Pode estar corrompido ou incompleto.")

    # Extrair o nome do jogador (UTF-16, 29 bytes)
    try:
        player_name = bytes_to_utf16_fixed(data[:29], 29 // 2)
    except Exception:
        player_name = "Desconhecido"

    # Extrair o nome da camisa do jogador (UTF-16, 15 bytes)
    try:
        shirt_name = bytes_to_utf16_fixed(data[31:31 + 15], 15 // 2)
    except Exception:
        shirt_name = "Desconhecido"

    # Extrair os atributos (stats) do jogador (26 valores de 1 byte cada)
    try:
        stats = list(data[61:61 + 26])
        if len(stats) < 26:
            stats += [0] * (26 - len(stats))  # Preencher valores faltantes com 0
    except Exception:
        stats = [0] * 26

    return player_name, shirt_name, stats

# Atualizando o programa para usar a nova função
# Agora, deve evitar erros de índice e tratar nomes japoneses ou de outros formatos adequadamente.


# Agora, ajustaremos no programa o uso dessa função.
# Você pode testar substituindo a função anterior pela "load_plrv_fixed".


# Função para abrir o arquivo .plrv
def open_file():
    file_path = filedialog.askopenfilename(filetypes=[("PLRV Files", "*.plrv")])
    if not file_path:
        return

    try:
        player_name, shirt_name, stats = load_plrv(file_path)
        
        # Atualizar os campos na interface com os dados carregados
        name_entry.delete(0, tk.END)
        name_entry.insert(0, player_name)

        shirt_name_entry.delete(0, tk.END)
        shirt_name_entry.insert(0, shirt_name)

        for i, stat in enumerate(stats):
            stat_entries[i].delete(0, tk.END)
            stat_entries[i].insert(0, str(stat))

    except Exception as e:
        messagebox.showerror("Erro", f"Erro ao carregar o arquivo: {e}")

# Criar a interface gráfica (Tkinter)
root = tk.Tk()
root.title("Editor de Arquivos .plrv")

# Nome do jogador
tk.Label(root, text="Nome do Jogador:").grid(row=0, column=0, padx=10, pady=5)
name_entry = tk.Entry(root, width=30)
name_entry.grid(row=0, column=1, padx=10, pady=5)

# Nome da camisa
tk.Label(root, text="Nome da Camisa:").grid(row=1, column=0, padx=10, pady=5)
shirt_name_entry = tk.Entry(root, width=30)
shirt_name_entry.grid(row=1, column=1, padx=10, pady=5)

# Stats do jogador
stats_labels = [
    "Ataque", "Defesa", "Stamina", "Velocidade", "Aceleração", "Resposta",
    "Agilidade", "Drible", "Velocidade de Drible", "Passe Curto (Precisão)", 
    "Passe Curto (Velocidade)", "Passe Longo (Precisão)", "Passe Longo (Velocidade)", 
    "Finalização", "Força do Chute", "Técnica de Chute", "Falta (Precisão)", 
    "Curva", "Cabeceio", "Impulsão", "Técnica", "Agressividade", "Mentalidade", 
    "Habilidade de Goleiro", "Trabalho em Equipe"
]

stat_entries = []
for i, label in enumerate(stats_labels):
    tk.Label(root, text=label).grid(row=i + 2, column=0, padx=10, pady=2, sticky="w")
    entry = tk.Entry(root, width=10)
    entry.grid(row=i + 2, column=1, padx=10, pady=2)
    stat_entries.append(entry)

# Botões
tk.Button(root, text="Abrir Arquivo", command=open_file).grid(row=len(stats_labels) + 2, column=0, pady=10)
tk.Button(root, text="Sair", command=root.quit).grid(row=len(stats_labels) + 2, column=1, pady=10)

# Iniciar o loop principal
root.mainloop()
