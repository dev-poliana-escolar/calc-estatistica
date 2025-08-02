from collections import Counter
from math import sqrt
import random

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
    n = len(lista_numero)
    media_valor = sum(lista_numero) / n

    soma_dos_quadrados = sum((x - media_valor) ** 2 for x in lista_numero)
    variacao = soma_dos_quadrados / (n - 1)
    return sqrt(variacao)

def gerar_lista_aleatoria(qtd, minimo, maximo):
    return [random.randint(minimo, maximo) for _ in range(qtd)]
