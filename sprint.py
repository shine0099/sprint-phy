import tkinter as tk

# ===== Gerenciador de tarefas =====

class Tarefa:
    def __init__(self, descricao, categoria):
        self.descricao = descricao
        self.categoria = categoria
        self.concluida = False

    def finalizar(self):
        self.concluida = True


class Gerenciador:
    def __init__(self):
        self.tarefas = []

    def adicionar(self, descricao, categoria):
        tarefa = Tarefa(descricao, categoria)
        self.tarefas.append(tarefa)

    def listar(self):
        return self.tarefas

    def marcar(self, indice):
        if 0 <= indice < len(self.tarefas):
            self.tarefas[indice].finalizar()


# ===== Interface =====

gerenciador = Gerenciador()

def atualizar_lista():
    lista.delete(0, tk.END)
    for i, tarefa in enumerate(gerenciador.listar()):
        status = "✔" if tarefa.concluida else "✘"
        texto = f"{i} - [{status}] {tarefa.descricao} ({tarefa.categoria})"
        lista.insert(tk.END, texto)

def adicionar_tarefa():
    desc = entrada_desc.get()
    cat = entrada_cat.get()
    gerenciador.adicionar(desc, cat)
    atualizar_lista()
    entrada_desc.delete(0, tk.END)
    entrada_cat.delete(0, tk.END)

def concluir_tarefa():
    selecionado = lista.curselection()
    if selecionado:
        gerenciador.marcar(selecionado[0])
        atualizar_lista()

# Janela
janela = tk.Tk()
janela.title("bloco de notas")

# Campos
entrada_desc = tk.Entry(janela, width=30)
entrada_desc.pack()

entrada_cat = tk.Entry(janela, width=30)
entrada_cat.pack()

# Botões
btn_add = tk.Button(janela, text="Adicionar", command=adicionar_tarefa)
btn_add.pack()

lista = tk.Listbox(janela, width=50)
lista.pack()

btn_concluir = tk.Button(janela, text="Concluir Selecionada", command=concluir_tarefa)
btn_concluir.pack()

atualizar_lista()
janela.mainloop()