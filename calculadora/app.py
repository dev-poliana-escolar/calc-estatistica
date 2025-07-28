from flask import Flask, render_template, request 
from collections import Counter
from math import sqrt
# import random
import datetime
import os

app = Flask(__name__)

lista_numero =[]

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

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        numeros_str = request.form['numeros']
        nome = request.form['nome']
        numeros = [int(x) for x in numeros_str.split(',') if x.strip().isdigit()]

        resultado = {
            'media': media(numeros),
            'moda': moda(numeros),
            'mediana': mediana(numeros),
            'desvio': desvio_padrao(numeros),
            'lista': numeros,
            'nome': nome,
            'data': datetime.datetime.now().strftime('%d/%m/%Y %H:%M:%S')
        }

        salvar_log_e_historico(nome, resultado['data'], numeros)

        return render_template('resultado.html', resultado=resultado)

    return render_template('index.html')

def salvar_log_e_historico(nome, datahora, numeros):
    pasta = "projeto-final-grupo-4-ilp"
    os.makedirs(pasta, exist_ok=True)

    caminho_log = os.path.join(pasta, "log.txt")
    with open(caminho_log, "a", encoding="utf-8") as log:
        log.write(f"Nome do usuário: {nome} | Data e hora: {datahora}\n")

    caminho_hist = os.path.join(pasta, "historico.txt")
    with open(caminho_hist, "a", encoding="utf-8") as hist:
        hist.write(f"\n=== Histórico de cálculos ===\nUsuário: {nome}\nData/hora: {datahora}\n")
        hist.write(f"Lista: {numeros}\n\n")

if __name__ == '__main__':
    app.run(debug=True)