# Implemente a solução aqui. 
# Definam e implementem todas as funções que julgarem necessárias.


import random
import statistics
from collections import Counter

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

def desvio_padrao(lista):
    return statistics.stdev(lista)

def gerar_lista_aleatoria(qtd, minimo=0, maximo=100):
    return [random.randint(minimo, maximo) for _ in range(qtd)]

#lista de teste

if __name__ == "__main__":
    lista = gerar_lista_aleatoria(10)
    print("Lista:", lista)

    soma = sum(lista)
    media = media_aritmetica(soma, len(lista))
    print("Média:", media)
    print("Mediana:", mediana(lista))
    print("Moda:", moda(lista))
    print("Desvio padrão:", desvio_padrao(lista))
#ainda não finalziado