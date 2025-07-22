# Implemente a solução aqui. 
# Definam e implementem todas as funções que julgarem necessárias.


import random
import statistics

def media_aritmetica(soma_elementos, numero_de_elementos):

    media = soma_elementos / numero_de_elementos

    return media

def moda(lista):

    from collections import Counter
    moda = Counter(lista)

    return moda.most_common(1)

def mediana(lista):
    
    lista_em_ordem = sorted(lista)
    numero_de_termos = len(lista_em_ordem)

    meio = numero_de_termos / 2

    return meio

def desvio_padrao(x):

    