
import random
from collections import Counter
from math import sqrt

def media(lista):

    quantidade_de_elementos = len(lista)

    media = sum(lista) / quantidade_de_elementos

    return media

def moda(lista):

    moda = Counter(lista)

    return moda.most_common(1)

def mediana(lista):
    
    lista_em_ordem = sorted(lista)
    numero_de_termos = len(lista_em_ordem)

    meio = numero_de_termos / 2

    if meio % 2 == 0:
        mediada = (lista_em_ordem[meio - 1] + lista_em_ordem[meio])
    else:
        mediada = lista_em_ordem[meio]
    return mediada

def desvio_padrao(lista):

    n = len(lista) # quantidade de elementos para está função

    soma_dos_quadrados = sum((x - media) for x in lista)

    variacao = soma_dos_quadrados / (n - 1)

    desvio = sqrt(variacao)

    return desvio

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