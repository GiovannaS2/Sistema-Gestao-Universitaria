import pickle
import tkinter as tk
from tkinter import messagebox, scrolledtext

# --- 1. CLASSES E LÓGICA (O "Cérebro") ---
class Pessoa:
    def __init__(self, nome, curso):
        self.nome = nome
        self.curso = curso

class Aluno(Pessoa):
    def __init__(self, nome, curso, n1, n2):
        super().__init__(nome, curso)
        self.__media = round((n1 + n2) / 2, 2)
    def obter_media(self): return self.__media
    def formatar_dados(self):
        status = "✅" if self.__media >= 6 else "❌"
        return f"ALUNO: {self.nome} | {self.curso} | Média: {self.__media} {status}"

class Professor(Pessoa):
    def __init__(self, nome, curso, salario):
        super().__init__(nome, curso)
        self.__salario = salario
    def formatar_dados(self):
        return f"PROF:  {self.nome} | {self.curso} | Salário: R$ {self.__salario:.2f}"

# --- 2. PERSISTÊNCIA (O "HD") ---
def salvar_sistema(lista):
    with open("dados_faculdade.pkl", "wb") as f:
        pickle.dump(lista, f)

def carregar_sistema():
    try:
        with open("dados_faculdade.pkl", "rb") as f:
            return pickle.load(f)
    except: return []

# --- 3. INTERFACE (A "Pele") ---
comunidade_faculdade = carregar_sistema()

def abrir_cadastro_aluno():
    janela_cad = tk.Toplevel(janela_principal)
    janela_cad.title("Cadastrar Aluno")
    janela_cad.geometry("250x300")

    tk.Label(janela_cad, text="Nome:").pack()
    ent_nome = tk.Entry(janela_cad)
    ent_nome.pack()

    tk.Label(janela_cad, text="Curso:").pack()
    ent_curso = tk.Entry(janela_cad)
    ent_curso.pack()

    tk.Label(janela_cad, text="Nota 1:").pack()
    ent_n1 = tk.Entry(janela_cad)
    ent_n1.pack()

    tk.Label(janela_cad, text="Nota 2:").pack()
    ent_n2 = tk.Entry(janela_cad)
    ent_n2.pack()

    def confirmar():
        try:
            novo = Aluno(ent_nome.get().capitalize(), ent_curso.get().capitalize(), 
                         float(ent_n1.get()), float(ent_n2.get()))
            comunidade_faculdade.append(novo)
            salvar_sistema(comunidade_faculdade)
            messagebox.showinfo("Sucesso", "Aluno cadastrado!")
            janela_cad.destroy()
        except: messagebox.showerror("Erro", "Verifique os dados!")

    tk.Button(janela_cad, text="Salvar", command=confirmar, bg="green", fg="white").pack(pady=10)

def abrir_cadastro_professor():
    janela_cad = tk.Toplevel(janela_principal)
    janela_cad.title("Cadastrar Professor")
    janela_cad.geometry("250x300")

    tk.Label(janela_cad, text="Nome:").pack()
    ent_nome = tk.Entry(janela_cad)
    ent_nome.pack()

    tk.Label(janela_cad, text="Curso:").pack()
    ent_curso = tk.Entry(janela_cad)
    ent_curso.pack()

    tk.Label(janela_cad, text="Salário:").pack()
    ent_salario = tk.Entry(janela_cad)
    ent_salario.pack()

    def confirmar():
        try:
            novo = Professor(ent_nome.get().capitalize(), ent_curso.get().capitalize(), 
                         float(ent_salario.get()))
            comunidade_faculdade.append(novo)
            salvar_sistema(comunidade_faculdade)
            messagebox.showinfo("Sucesso", "Professor cadastrado!")
            janela_cad.destroy()
        except: messagebox.showerror("Erro", "Verifique os dados!")

    tk.Button(janela_cad, text="Salvar", command=confirmar, bg="green", fg="white").pack(pady=10)

def remover_cadastro_visual():
    janela_rem = tk.Toplevel(janela_principal)
    janela_rem.title("Remover Registro")
    janela_rem.geometry("250x150")

    tk.Label(janela_rem, text="Nome para remover:").pack(pady=5)
    ent_nome = tk.Entry(janela_rem)
    ent_nome.pack()

    def confirmar_remocao():
        nome_busca = ent_nome.get().capitalize()
        encontrado = None
        
        for p in comunidade_faculdade:
            if p.nome == nome_busca:
                encontrado = p
                break
        
        if encontrado:
            if messagebox.askyesno("Confirmar", f"Deseja remover {nome_busca}?"):
                comunidade_faculdade.remove(encontrado)
                salvar_sistema(comunidade_faculdade)
                messagebox.showinfo("Sucesso", "Registro removido!")
                janela_rem.destroy()
        else:
            messagebox.showwarning("Erro", "Nome não encontrado.")

    tk.Button(janela_rem, text="Remover", command=confirmar_remocao, bg="orange").pack(pady=10)

def ver_relatorio():
    janela_rel = tk.Toplevel(janela_principal)
    janela_rel.title("Relatório")
    
    txt = scrolledtext.ScrolledText(janela_rel, width=50, height=15)
    txt.pack()
    
    for p in comunidade_faculdade:
        txt.insert(tk.END, p.formatar_dados() + "\n")

# --- JANELA PRINCIPAL ---
janela_principal = tk.Tk()
janela_principal.title("Faculdade X Manager")
janela_principal.geometry("300x250")

tk.Label(janela_principal, text="SISTEMA FACULDADE X", font=("Arial", 16)).pack(pady=10)

tk.Button(janela_principal, text="Cadastrar Aluno", width=20, command=abrir_cadastro_aluno).pack(pady=5)
tk.Button(janela_principal, text= "Cadastrar Professor", width= 20, command= abrir_cadastro_professor).pack(pady=5)
tk.Button(janela_principal, text="Ver Relatório", width=20, command=ver_relatorio).pack(pady=5)
tk.Button(janela_principal, text="Remover Aluno ou Professor", width=20, bg="red", fg="white", command=remover_cadastro_visual).pack(pady=5)
tk.Button(janela_principal, text="Sair", width=20, bg="red", fg="white", command=janela_principal.quit).pack(pady=20)

janela_principal.mainloop()