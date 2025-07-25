# Informações do usuário: Nome, lista de numeros 
import os
import datetime
from menu import menu

lista_numero = []

def insereNumeros():
     while True:
        qtd_numeros = int(input("Informe a quantidade de números que serão digitados: "))

        for i in range(qtd_numeros):
            numero = int(input(f"Digite o número {i+1} da sua lista de números: "))
            lista_numero.append(numero)

        op = input("Deseja adicionar mais números? (s/n): ").lower()
        while op not in ['s', 'n']:
            print("Opção inválida")
            op = input("Deseja adicionar mais números? (s/n): ").lower()
        
        if op == 'n':
            print(lista_numero)
            break
            
    
 

def info_user():
    datetime_login = datetime.datetime.now()
    nome = input("Informe seu nome: ")
    
   
    op_inserir_numeros = int(input("Digite 1 para criar sua própria lista de números ou 2 para criar uma aleatória: " ))
    
        
    if op_inserir_numeros == 1:
        insereNumeros()
        menu()
    elif op_inserir_numeros == 2:
        
        pass
        # criar uma aleatoria
    else:
        print("Opção inválida")


    if not os.path.exists("projeto-final-grupo-4-ilp/log.txt"):
        with open("projeto-final-grupo-4-ilp/log.txt","x", encoding="utf-8") as log:
            log.write(f"Nome do usuário: {nome} | Data e hora: {datetime_login.strftime('%c')}\n")
    else:
        with open("projeto-final-grupo-4-ilp/log.txt","a", encoding="utf-8") as log:
            log.write(f"Nome do usuário: {nome} | Data e hora: {datetime_login.strftime('%c')}\n")

info_user()