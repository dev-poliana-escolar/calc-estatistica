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
    contagem = Counter(lista_numero)
    max_freq = max(contagem.values())

    modas = [num for num, freq in contagem.items() if freq == max_freq]

    # Se todos os elementos aparecem 1 vez, não há moda
    if len(modas) == len(lista_numero):
        return "Amodal"  # ou "Sem moda", se preferir
    elif len(modas) == 1:
        return modas[0]
    else:
        return modas  # múltiplas modas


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
    desvio = 0

    if (n>1):
        media = sum(lista_numero)/n
        soma_dos_quadrados = sum((x - media)**2 for x in lista_numero)

        variacao = soma_dos_quadrados / (n - 1)

        desvio = sqrt(variacao)

    return desvio

def gerar_lista_aleatoria():
    global lista_numero
    while True:
        try:
            qtd = int(input("Quantidade de números a gerar: "))
            minimo = int(input("Valor MÍNIMO possível: "))
            maximo = int(input("Valor MÁXIMO possível: "))
            
            if minimo > maximo:
                print("O valor mínimo não pode ser maior que o máximo. Tente novamente.")
                continue

            lista_numero = [random.randint(minimo, maximo) for _ in range(qtd)]
            break 
        except ValueError:
            print("Por favor, digite apenas valores numéricos inteiros.")
            
def menu():
    print("\t ---- CALCULADORA ESTRATOSFÉRICA ----\nOpções de operações: \
          \n1 - Média\n2 - Mediana\n3 - Moda\n4 - Desvio padrão\n5 - Todas operações\n0 - SAIR")
    
    op = int(input("Digite o número que corresponde a sua opção: "))
    resultado = ""
    nome_operacao = ""
    if op ==1:
        nome_operacao = "Média"
        resultado = f"Média da lista {lista_numero} é: {media(lista_numero):.2f}"
    elif op == 2:
        nome_operacao = "Mediana"
        resultado = f"Mediana da lista {lista_numero} é: {mediana(lista_numero)}"
    elif op ==3:
        nome_operacao = "Moda"
        resultado = f"Moda da lista {lista_numero} é: {moda(lista_numero)}"
    elif op ==4:
        nome_operacao = "Desvio padrão"
        resultado = f"Desvio da lista {lista_numero} é: {desvio_padrao(lista_numero):.2f}"
    elif op ==5:
        nome_operacao = "Todas as operações"
        resultado += f"Média da lista {lista_numero} é: {media(lista_numero):.2f}\n"
        resultado += f"Mediana da lista {lista_numero} é: {mediana(lista_numero)}\n"
        resultado += f"Moda da lista {lista_numero} é: {moda(lista_numero)}\n"
        resultado += f"Desvio padrão da lista {lista_numero} é: {desvio_padrao(lista_numero):.2f}"
    elif op == 0:
        nome_operacao = "Programa Encerrado."
        resultado = "Finalizou o programa."
    
    print(resultado)
    return nome_operacao, resultado

def info_user():
    datetime_login = datetime.datetime.now()
    nome = input("Informe seu nome: ")
    
    op_inserir_numeros = int(input("Digite 1 para criar sua própria lista de números ou 2 para criar uma aleatória: " ))
        
    if op_inserir_numeros == 1:
        insereNumeros()

    elif op_inserir_numeros == 2:
        gerar_lista_aleatoria()
        print("Lista gerada:", lista_numero)
    else:
        print("Opção inválida")

    
    def caminho_relativo(arquivo):
        #Garante que o arquivo seja salvo dentro da pasta 'projeto-final-grupo-4-ilp'
        if os.path.basename(os.getcwd()) == "projeto-final-grupo-4-ilp":
            return arquivo
        else:
            return os.path.join("projeto-final-grupo-4-ilp", arquivo)
    
    while True:
        nome_operacao ,resultado_operacao = menu()
        linha_log = f"Nome do usuário: {nome} | Data e hora: {datetime_login.strftime('%c')} | Operação: {nome_operacao}\n"
        caminho_log = caminho_relativo("log.txt")
        caminho_hist = caminho_relativo("historico.txt")

        # Cria a pasta se necessário (caso esteja fora e ela não exista)
        for caminho in [caminho_log, caminho_hist]:
            pasta = os.path.dirname(caminho)
            if pasta and not os.path.exists(pasta):
                os.makedirs(pasta) # Se a pasta não existe, crie

        # Escreve no log.txt (modo "x" só se ainda não existir, senão "a")
        modo = "x" if not os.path.exists(caminho_log) else "a"
        with open(caminho_log, modo, encoding="utf-8", newline="\n") as log:
            log.write(linha_log)

    
        modo = "x" if not os.path.exists(caminho_hist) else "a"
        with open(caminho_hist, modo, encoding="utf-8", newline="\n") as hist:
            hist.write(f"\n\t==== Histórico de cálculos ====\n")
            hist.write(f"Usuário: {nome}\nData/hora: {datetime_login.strftime('%c')}\n")
            hist.write(f"Lista de números fornecida/criada:\n{lista_numero}\n")
            hist.write(f"Resultados dos cálculos: \n{resultado_operacao}\n")
            
        continuar = input("\nDeseja realizar outra operação? (s/n): ").lower()
        while continuar not in ['s', 'n']:
            continuar = input("Resposta inválida. Deseja realizar outra operação com a mesma lista? (s/n): ").lower()
        if continuar == 'n':
            print("Programa finalizado.")
            break

        nova_lista = input("\nDeseja criar uma nova lista de números? (s/n): ").lower()
        while nova_lista not in ['s', 'n']:
            nova_lista = input("Resposta inválida. Deseja criar uma nova lista? (s/n): ").lower()
            
        if nova_lista == 's':
            lista_numero.clear()
            op_inserir_numeros = int(input("Digite 1 para criar sua própria lista de números ou 2 para criar uma aleatória: "))
            if op_inserir_numeros == 1:
                insereNumeros()
            elif op_inserir_numeros == 2:
                gerar_lista_aleatoria()
                print("Lista gerada:", lista_numero)
            else:
                print("Opção inválida")

info_user()