import random
import os
import sys
import time
import webbrowser

def abrir_janelas():
    url = [
        "https://www.google.com",
        "https://www.youtube.com",
        "https://www.wikipedia.org",
        "https://www.pr.senac.br"
    ]
    for i in url:
        webbrowser.open(i)

def jogar():
    opcoes = 6
    escolhido = random.randint(1, opcoes)
    #campo de entrada de número
    try:
        escolha = int(input(f"Escolha um número entre 1 e {opcoes}"))
        if escolha < 1 or escolha > opcoes:
            raise ValueError("Número fora do intervalo permitido!")
    except ValueError as e:
        print("Entrada inválida ", e)
        jogar()
    if escolha == escolhido:
        print("Bye Bye, seu PC será desligado! 👻")
        abrir_janelas()
        time.sleep(5)
        if sys.platform == 'win32':
            os.system("shutdown /s /t 1")
        elif sys.platform == 'linux' or sys.platform == 'linux2':
            os.system("shutdown now")
        elif sys.platform == 'darwin':
            os.system("shutfow -h now")
    else:
        print("Você está seguro, por enquanto! 😁")

def regras():
    print("""
    Regras do jogo:
    1. Você deve escolher um número entre 1 e 6
    2. Se você acertar o PC será desligado!
    3. Ao escolher um número diferente, o jogo continuará
    """)

def menu_principal():
    print("Menu Principal")
    print("1. Iniciar Jogo")
    print("2. Ver regras")
    print("3. Sair")

    escolha = int(input("Escolha uma opção: "))
    if escolha == 1:
        jogar()
    if escolha == 2:
        regras()
    if escolha == 3:
        print("Saindo!")


menu_principal()
    

