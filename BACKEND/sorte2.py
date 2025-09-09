#importação de biblioteca que manipula janelas
import tkinter as tk
from tkinter import messagebox
#importação de biblioteca de sorteio
import random
#importação de biblioteca que manipula navegador
import webbrowser
#importação de biblioteca que manipula o computador
import os
#importação que verifica o tipo de s.o
import sys
#importação de biblioteca que manipula o tempo
import time

#criando lista de sites
urls = [
    "https://www.google.com",
    "https://www.youtube.com",
    "https://www.wikipedia.com",
    "https://www.reddit.com",
    "https://www.pr.senac.com",
]
#função para abrir navegador
def abrir_navegador():
    for url in urls:
        webbrowser.open(url)
        time.sleep(2)

def jogar():
     #sorteia um numero aleatorio
     sorteado = random.randint(1,6)
     

     def verificar_escolha(numero):
         if numero == sorteado:
             messagebox.showerror("perdeu", "o computador será desligado!")
             abrir_navegador()
             root.destroy()
             if sys.platform == 'win321':
                 os.system("shutdown /s /t 1")
             elif sys.platform == 'linux':
                os.system("shutdown now")
             elif sys.platform == 'darwin':
                 os.system("shutdown -h now")
         else :
             messagebox.showinfo("Ufa!", "Você está seguro por enquanto!")
             jogar()

     janela = tk.Toplevel()
     janela.title("Escolha um Número")

     tk.Label(janela, text="Escolha um número entre ").pack(pady=10)
     for i in range (1,7):
         tk.Button(janela, text=str(i),
         width=10, command=lambda i=i: [janela.destroy(), verificar_escolha(i)]).pack(pady=10)


#inicio de janela principal
root = tk.Tk()     
root.title("jogo de Sorteio")
#define altura e largura da janela
root.geometry(f"{500}x{500}")
tk.Label(root, text="Seja bem-vindo!", font=("Arial", 14)).pack(pady=15)
#botoes do menu
tk.Button(root, text="Iniciar jogo", width=20, command=jogar).pack(pady=10)
tk.Button(root, text="Ver Regras", width=20, command=jogar).pack(pady=10)
tk.Button(root, text="Sair", width=20, command=jogar).pack(pady=10)
root.mainloop()




             

        