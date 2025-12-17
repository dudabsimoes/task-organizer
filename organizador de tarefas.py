import tkinter as tk
from tkinter import messagebox

# Função para Adicionar Tarefa com Prioridade
def adicionar_tarefa():
    tarefa = entrada_tarefa.get().strip()
    prioridade = prioridade_var.get()

    if tarefa == "":
        messagebox.showwarning("Aviso", "Digite uma tarefa antes de adicionar!")
        return
    
    # Formatar Tarefa Exibida na Lista
    tarefa_formatada = f"[{prioridade}] {tarefa}"

    lista_tarefas.insert(tk.END, tarefa_formatada)

    # Limpar a Entrada
    entrada_tarefa.delete(0, tk.END)

# Função para Conclusão de Tarefa
def concluir_tarefa():
    try: # Seleciona o índice da tarefa marcada
        indice = lista_tarefas.curselection()[0]
        tarefa = lista_tarefas.get(indice)

        # Evita marcar duas vezes
        if tarefa.startswith("✔"):
            return
        
        # Marca como concluída
        tarefa_concluida = f"✔ {tarefa}"

        # Atualiza na lista
        lista_tarefas.delete(indice)
        lista_tarefas.insert(indice, tarefa_concluida)

        # Visual Diferente
        lista_tarefas.itemconfig(indice, fg="gray")
    
    except:
        pass # Caso nada seja selecionado!

# Janela Principal
janela = tk.Tk()
janela.title("Organizador de Tarefas")
janela.geometry("450x500")
janela.config(bg="#EDE1FA")

# Título Principal
titulo = tk.Label(
    janela,
    text="Organizador de Tarefas",
    font=("Arial", 18, "bold"),
    bg="#F5F5F5",
    fg="#000000" # cor do texto
)
titulo.pack(pady=15)

# Entrada de Tarefa
entrada_tarefa = tk.Entry(
    janela, 
    width=35, 
    font=("Arial", 12)
)
entrada_tarefa.pack(pady=10)

# Seleção de Prioridade
label_prioridade = tk.Label(
    janela,
    text="Prioridade:",
    font=("Arial", 12),
    bg="#F7F7FF",
    fg="#000000"
)
label_prioridade.pack()

prioridade_var = tk.StringVar()
prioridade_var.set("Média") # padrão

combo_prioridade = tk.OptionMenu(
    janela,
    prioridade_var,
    "Alta",
    "Média",
    "Baixa"
)
combo_prioridade.config(width=10)
combo_prioridade.pack(pady=5)

# Botão de Adicionar Tarefa
btn_add = tk.Button(
    janela,
    text="Adicionar",
    width=15,
    bg='#C8D1FF',
    command=adicionar_tarefa 
)
btn_add.pack(pady=10)

botao_concluir = tk.Button(
    janela,
    text="Concluir Tarefa",
    command=concluir_tarefa,
    width=15,
    bg='#76BA1B',
    fg="white"
)
botao_concluir.pack(pady=5)

# Função Excluir Tarefa
def excluir_tarefa():
    try:
        indice = lista_tarefas.curselection()[0]
        lista_tarefas.delete(indice)
    except:
        pass # para evitar erros se nenhum item for selecionado

botao_excluir = tk.Button(
    janela,
    text="Excluir Tarefa",
    command=excluir_tarefa,
    width=15,
    bg='#D9534F',
    fg="white"
)
botao_excluir.pack(pady=5)

# Listbox de Tarefas
lista_tarefas = tk.Listbox(
    janela,
    width=45,
    height=12,
    font=("Arial", 11)
)
lista_tarefas.pack(pady=10)

# Executar Janela
janela.mainloop()