from flask import Flask, render_template, request 
from collections import Counter
from math import sqrt
import random
import datetime
import os

app = Flask(__name__)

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



def salvar_log_e_historico(nome, datahora, operacoes, numeros):
    pasta = "arquivos"
    os.makedirs(pasta, exist_ok=True)

    caminho_log = os.path.join(pasta, "log.txt")
    with open(caminho_log, "a", encoding="utf-8") as log:
        log.write(f"Nome do usuário: {nome} | Data e hora: {datahora}\n")

    caminho_hist = os.path.join(pasta, "historico.txt")
    with open(caminho_hist, "a", encoding="utf-8", newline="\n") as hist:
        hist.write(f"\n=== Histórico de cálculos ===\nUsuário: {nome}\nData/hora: {datahora}\n")
        hist.write(f"Lista: {numeros}\n")
        hist.write(f"Resultado do cálculo: {operacoes}\n")

@app.route('/', methods=['GET', 'POST'])
def index():
    # se o metodo é post
    if request.method == 'POST':
        nome = request.form['nome'] 

        # se todos os itens estiverem preenchidos, peque o valor
        if all(request.form.get(x) for x in ['qtd', 'minimo', 'maximo']):
            qtd = int(request.form['qtd'])
            minimo = int(request.form['minimo'])
            maximo = int(request.form['maximo'])
            numeros = gerar_lista_aleatoria(qtd, minimo, maximo) # gere lista aleatoria
        else:
            numeros_str = request.form['numeros']
            numeros = [int(x) for x in numeros_str.split(',') if x.strip().isdigit()] # pegue todos os numeros
    

        resultado = {
            'media': media(numeros),
            'moda': moda(numeros),
            'mediana': mediana(numeros),
            'desvio': desvio_padrao(numeros),
            'lista': numeros,
            'nome': nome,
            'data': datetime.datetime.now().strftime('%d/%m/%Y %H:%M:%S')
        }

        operacoes = (f"\nMédia: {resultado['media']}\nMediana: {resultado['mediana']}\nModa: {resultado['moda']}\nDesvio padrão: {resultado['desvio']}")

        salvar_log_e_historico(nome, resultado['data'], operacoes, numeros)

        return render_template('resultado.html', resultado=resultado)

    return render_template('index.html')

        

if __name__ == '__main__':
    app.run(debug=True)