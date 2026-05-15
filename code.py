import sqlite3
import tkinter as tk

conexao = sqlite3.connect("banco.db")
cursor = conexao.cursor()

cursor.execute(
"""
CREATE TABLE IF NOT EXISTS contas_bancarias (
id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
titular TEXT NOT NULL,
saldo FLOAT NOT NULL,
cpf TEXT NOT NULL UNIQUE
)""")

def add_conta():
    nomec = str(nome.get())
    saldoc = float(saldo.get())
    cpfc = str(cpf.get())
    try:
        cursor.execute(f"""INSERT INTO contas_bancarias
                    (titular, saldo, cpf) VALUES
                    ('{nomec}', {saldoc}, '{cpfc}')""")
        conexao.commit()
    except:
        txt = tk.Label(janela, text="Erro em cadastrar conta!", font=("Helvetica", 14), fg="#939393")
        txt.place(relx=0.5, rely=0.9, anchor='center')
        janela.after(2000, lambda: txt.destroy())

def atualizar_saldo():
    novo_saldo = float(saldo.get())
    cpfc = str(cpf.get())
    try:
        cursor.execute(f"""UPDATE contas_bancarias
                       SET saldo = {novo_saldo}
                       WHERE cpf = {cpfc}""")
        conexao.commit()
    except:
        txt = tk.Label(janela, text="Erro em atualizar saldo!", font=("Helvetica", 14), fg="#939393")
        txt.place(relx=0.5, rely=0.9, anchor='center')
        janela.after(2000, lambda: txt.destroy())

atual = True

def trocar_botao():
    global atual
    if atual:
        atual = False
        botao.config(text='Atualizar', command=atualizar_saldo)
        saldotxt.config(text="Novo Saldo")
        nome.config(state="disabled")
        troca.config(text='Realizar Cadastro')
    else:
        atual = True
        botao.config(text='Cadastrar', command=add_conta)
        saldotxt.config(text="Saldo")
        nome.config(state="normal")
        troca.config(text='Atualizar Saldo')


# cursor.execute("""UPDATE contas_bancarias
#                SET saldo = 9000
#                WHERE id =
# """)
# cursor.execute("""SELECT id, titular, saldo, cpf FROM contas_bancarias WHERE saldo < 0""")
# cursor.execute("DELETE FROM contas_bancarias WHERE id = 1")

# for conta in contas:
#     id, titular, saldo, cpf = conta
#     print(f"""ID = {id}
# TITULAR = {titular}
# SALDO = {saldo}
# CPF = {cpf}
# """)

janela = tk.Tk()
janela.title("Login Conta Bancária")
janela.geometry("400x400")
janela.minsize(400, 400)
janela.maxsize(400, 400)

texto = tk.Label(janela, text="Cadastro Conta Bancária", font=("Helvetica", 15, 'bold'))
texto.place(relx=0.5, rely=0.06, anchor='center')

nometxt = tk.Label(janela, text="Nome", font=("Helvetica", 15, 'bold'), fg="#717171")
nometxt.place(relx=0.1, rely=0.1)
nome = tk.Entry(janela, font=("Helvetica", 15), width=30)
nome.place(relx=0.1, rely=0.18)

saldotxt = tk.Label(janela, text="Saldo", font=("Helvetica", 15, 'bold'), fg="#717171")
saldotxt.place(relx=0.1, rely=0.3)
saldo = tk.Entry(janela, font=("Helvetica", 15), width=30)
saldo.place(relx=0.1, rely=0.38)


cpftxt = tk.Label(janela, text="CPF", font=("Helvetica", 15, 'bold'), fg="#717171")
cpftxt.place(relx=0.1, rely=0.5)
cpf = tk.Entry(janela, font=("Helvetica", 15), width=30)
cpf.place(relx=0.1, rely=0.58)

botao = tk.Button(janela, text="Cadastrar", font=("Helvetica", 15, 'bold'), command=add_conta)
botao.place(relx=0.5, rely=0.75, anchor='center')

troca = tk.Button(janela, text="Atualizar Saldo", font=("Helvetica", 11, 'bold'), command=trocar_botao)
troca.place(relx=0.83, rely=0.75, anchor='center')


janela.mainloop()
