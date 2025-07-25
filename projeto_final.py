# Implemente a solução aqui. 
# Definam e implementem todas as funções que julgarem necessárias.


import os
import datetime
import random
from collections import Counter
from math import sqrt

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
            
def media(lista_numero):

    quantidade_de_elementos = len(lista_numero)

    media = sum(lista_numero) / quantidade_de_elementos

    return media

def moda(lista_numero):

    moda = Counter(lista_numero)

    return moda.most_common(1)[0][0]

def mediana(lista_numero):
    if not lista_numero:
        return None
    lista_ordenada = sorted(lista_numero)
    n = len(lista_ordenada)
    meio = n // 2

    if n % 2 == 0:
        return (lista_ordenada[meio - 1] + lista_ordenada[meio]) / 2
    else:
        return lista_ordenada[meio]

def desvio_padrao(lista_numero):

    n = len(lista_numero) # quantidade de elementos para está função
    media = sum(lista_numero)/n
    soma_dos_quadrados = sum((x - media)**2 for x in lista_numero)

    variacao = soma_dos_quadrados / (n - 1)

    desvio = sqrt(variacao)

    return desvio

def gerar_lista_aleatoria(qtd, minimo=0, maximo=100):
    return [random.randint(minimo, maximo) for _ in range(qtd)]


def menu():
    print("\t ---- CALCULADORA ESTRATOSFÉRICA ----\nOpções de operações: \
          \n1 - Média\n2 - Mediana\n3 - Moda\n4 - Desvio padrão\n5 - Todas operações\n0 - SAIR")
    
    op = int(input("Digite o número que corresponde a sua opção: "))
    if op ==1:
        print(f"Média da lista {lista_numero} é: {media(lista_numero)}")
    elif op == 2:
        print(f"Mediana da lista {lista_numero} é: {mediana(lista_numero)}")
    elif op ==3:
        print(f"Moda da lista {lista_numero} é: {moda(lista_numero)}")
    elif op ==4:
        print(f"Desvio da lista {lista_numero} é: {desvio_padrao(lista_numero)}")
    elif op ==5:
        print(f"Média da lista {lista_numero} é: {media(lista_numero)}")
        print(f"Mediana da lista {lista_numero} é: {mediana(lista_numero)}")
        print(f"Moda da lista {lista_numero} é: {moda(lista_numero)}")
        print(f"Desvio padrão da lista {lista_numero} é: {desvio_padrao(lista_numero)}")
    elif op == 0:
        print("Obrigada! Volte sempre que precisar.")
    
 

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