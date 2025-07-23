# Informações do usuário: Nome, lista de numeros 
import os
import datetime

lista_numero = []

def insereNumeros():
    qtd_numeros = int(input("Informe a quantidade de números que serão digitados: "))

    for i in range(qtd_numeros):
        numero = int(input(f"Digite o número {i+1} da sua lista de números: "))
        lista_numero.append(numero)
    executando = True
    while executando:
        op = input("Deseja adicionar mais números? (s/n):").lower()
        while (op == 's'):
            insereNumeros()
            op = input("Deseja adicionar mais números? (s/n):").lower()

        if op not in ["s", "n"]:
            print("Opção inválida")
            continue
        if op == "n":
            executando = False
            print(lista_numero)
    
 

def info_user():
    datetime_login = datetime.datetime.now()
    nome = input("Informe seu nome: ")
    
    op_inserir_numeros = input("Deseja criar sua própria lista de numeros? (s/n):" ).lower()
        
    if op_inserir_numeros == "s":
        insereNumeros()
    elif op_inserir_numeros == "n":
        pass
        # criar uma aleatoria
    else:
        print("Opção inválida")

    
    

    if not os.path.exists("projeto-final-grupo-4-ilp/log.txt"):
        with open("projeto-final-grupo-4-ilp/log.txt","x", encoding="utf-8") as log:
            log.write(repr(f"Nome do usuário: {nome} | Data e hora: {datetime_login.strftime('%c')}"))
    else:
        with open("projeto-final-grupo-4-ilp/log.txt","a", encoding="utf-8") as log:
            log.write(repr(f"Nome do usuário: {nome} | Data e hora: {datetime_login.strftime('%c')}"))

info_user()