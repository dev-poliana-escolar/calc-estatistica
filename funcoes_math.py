
import random
from collections import Counter
from math import sqrt

def media(lista_numero):

    quantidade_de_elementos = len(lista_numero)

    media = sum(lista_numero) / quantidade_de_elementos

    return media

def moda(lista_numero):

    moda = Counter(lista_numero)

    return moda.most_common(1)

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

    soma_dos_quadrados = sum((x - media) for x in lista_numero)

    variacao = soma_dos_quadrados / (n - 1)

    desvio = sqrt(variacao)

    return desvio

def gerar_lista_aleatoria(qtd, minimo=0, maximo=100):
    return [random.randint(minimo, maximo) for _ in range(qtd)]

#lista de teste

# if __name__ == "__main__":
#     lista = gerar_lista_aleatoria(10)
#     print("Lista:", lista)

#     soma = sum(lista)
#     media = media(soma, len(lista))
#     print("Média:", media)
#     print("Mediana:", mediana(lista))
#     print("Moda:", moda(lista))
#     print("Desvio padrão:", desvio_padrao(lista))
#ainda não finalziado