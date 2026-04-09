import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

def enviar():
    nome= entrada_nome.get()
    idade= entrada_idade.get()
    escolaridade= combo_escolaridade.get()
    area= area.get()
    

    mensagem  = f"Nome: {nome}\n Idade:{idade}\n Ecolaridade:{escolaridade}\n Area:{area}"
    messagebox.showinfo("Dados Informados",mensagem)

janela = tk.Tk()
janela.title("Formulario de cadastro")

label_dados = tk.Label(janela,text= "Dados pessoais")
label_dados.pack()

#entrada de texto
tk.Label(janela, text="Nome:", font=("Arial")).grid(row=1, column=0)
entrada_nome= tk.Entry(janela, font=("Arial"))
entrada_nome.grid(row=1, column=1)

tk.Label(janela, text="Idade:", font=("Arial")).grid(row=1, column=0)