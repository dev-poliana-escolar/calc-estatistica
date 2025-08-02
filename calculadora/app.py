from collections import Counter
from math import sqrt
import random
import datetime
import os
from flask import Flask, render_template, request, session, redirect, url_for
from dotenv import load_dotenv
import os

load_dotenv() 

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")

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



def salvar_log_e_historico(nome, datahora, resultado, lista_numeros, descricao_operacoes):
    pasta = "arquivos"
    os.makedirs(pasta, exist_ok=True)

    caminho_log = os.path.join(pasta, "log.txt")
    with open(caminho_log, "a", encoding="utf-8") as log:
        log.write(f"Nome do usuário: {nome} | Data e hora: {datahora} | Operações: {', '.join(descricao_operacoes)}\n ")

    caminho_hist = os.path.join(pasta, "historico.txt")
    with open(caminho_hist, "a", encoding="utf-8", newline="\n") as hist:
        hist.write(f"\n=== Histórico de cálculos ===\nUsuário: {nome}\nData/hora: {datahora}\n")
        hist.write(f"Lista: {lista_numeros}\n")
        hist.write(f"Resultado do cálculo:\n")
        for chave, valor in resultado.items():
            hist.write(f"{chave.capitalize()}: {valor}\n")

@app.route('/', methods=['GET', 'POST'])
def index():
    # se o metodo é post
    if request.method == 'POST':
        nome = request.form['nome'] 
        data = datetime.datetime.now().strftime('%d/%m/%Y %H:%M:%S')

        # se todos os itens estiverem preenchidos, peque o valor
        try:
            if all(request.form.get(x) for x in ['qtd', 'minimo', 'maximo']):
                qtd = int(request.form['qtd'])
                minimo = int(request.form['minimo'])
                maximo = int(request.form['maximo'])
                lista_numeros = gerar_lista_aleatoria(qtd, minimo, maximo) # gere lista aleatoria
            else:
                numeros_str = request.form['numeros']
                lista_numeros = [int(x) for x in numeros_str.split(',') if x.strip().isdigit()] # pegue todos os numeros
    
            operacoes_escolhidas = request.form.getlist('operacoes')
            operacoes_realizadas = {}
            descricao_operacoes = []
            

            if 'media' in operacoes_escolhidas:
                operacoes_realizadas['media'] = media(lista_numeros)
                descricao_operacoes.append('Média')
            if 'moda' in operacoes_escolhidas:
                operacoes_realizadas['moda'] = moda(lista_numeros)
                descricao_operacoes.append('Moda')
            if 'mediana' in operacoes_escolhidas:
                operacoes_realizadas['mediana'] = mediana(lista_numeros)
                descricao_operacoes.append('Mediana')
            if 'desvio' in operacoes_escolhidas:
                operacoes_realizadas['desvio'] = desvio_padrao(lista_numeros)
                descricao_operacoes.append('Desvio Padrão')

            # Caso nenhuma opção seja marcada, faz tudo
            if not operacoes_escolhidas:
                operacoes_realizadas['media'] = media(lista_numeros)
                operacoes_realizadas['moda'] = moda(lista_numeros)
                operacoes_realizadas['mediana'] = mediana(lista_numeros)
                operacoes_realizadas['desvio'] = desvio_padrao(lista_numeros)
                descricao_operacoes = ['Todas as operações']

        
        except ZeroDivisionError:
            return render_template("erro.html", mensagem="Não é possível dividir por zero.")
        except ValueError as ve:
            return render_template("erro.html", mensagem=str(ve))
        except Exception as e:
            return render_template("erro.html", mensagem="Erro inesperado: " + str(e))
       

           
        resultado = {
            "nome": nome,
            "data":data,
            "lista":lista_numeros,
            "operacao": operacoes_realizadas
        }

        session['nome'] = nome
        session['lista'] = lista_numeros

    
        salvar_log_e_historico(nome, data, operacoes_realizadas, lista_numeros, descricao_operacoes)

        return render_template('resultado.html', resultado=resultado)

    return render_template('index.html')


@app.route('/repetir', methods=['POST'])
def repetir():
    acao = request.form.get('acao')

    if acao == 'mesma':
        if 'lista' not in session or 'nome' not in session:
            return redirect(url_for('index'))

        return render_template('repetir.html', nome=session['nome'], lista=session['lista'])

    elif acao == 'nova':
        return redirect(url_for('nova_lista'))

    return redirect(url_for('index'))

@app.route('/calc_mesma_lista', methods=['POST'])
def calc_mesma_lista():
    nome = session.get('nome')
    lista = session.get('lista')

    if not nome or not lista:
        return redirect(url_for('index'))

    operacoes_escolhidas = request.form.getlist('operacoes')
    operacoes_realizadas = {}
    descricao_operacoes = []

    if 'media' in operacoes_escolhidas:
        operacoes_realizadas['media'] = media(lista)
        descricao_operacoes.append('Média')
    if 'moda' in operacoes_escolhidas:
        operacoes_realizadas['moda'] = moda(lista)
        descricao_operacoes.append('Moda')
    if 'mediana' in operacoes_escolhidas:
        operacoes_realizadas['mediana'] = mediana(lista)
        descricao_operacoes.append('Mediana')
    if 'desvio' in operacoes_escolhidas:
        operacoes_realizadas['desvio'] = desvio_padrao(lista)
        descricao_operacoes.append('Desvio Padrão')

    # Caso nenhuma opção seja marcada, faz tudo
    if not operacoes_escolhidas:
        operacoes_realizadas['media'] = media(lista)
        operacoes_realizadas['moda'] = moda(lista)
        operacoes_realizadas['mediana'] = mediana(lista)
        operacoes_realizadas['desvio'] = desvio_padrao(lista)
        descricao_operacoes = ['Todas as operações']

    data = datetime.datetime.now().strftime('%d/%m/%Y %H:%M:%S')

    salvar_log_e_historico(nome, data, operacoes_realizadas, lista, descricao_operacoes)

    resultado = {
        "nome": nome,
        "data": data,
        "lista": lista,
        "operacao": operacoes_realizadas
    }

    return render_template("resultado.html", resultado=resultado)

@app.route('/nova_lista', methods=['GET', 'POST'])
def nova_lista():
    nome = session.get('nome', '')  # mantém o nome da sessão, se existir

    if request.method == 'POST':
        # processa os dados enviados no formulário da nova lista

        try:
            if all(request.form.get(x) for x in ['qtd', 'minimo', 'maximo']):
                qtd = int(request.form['qtd'])
                minimo = int(request.form['minimo'])
                maximo = int(request.form['maximo'])
                lista_numeros = gerar_lista_aleatoria(qtd, minimo, maximo) 
            else:
                numeros_str = request.form['numeros']
                lista_numeros = [int(x) for x in numeros_str.split(',') if x.strip().isdigit()]

            operacoes_escolhidas = request.form.getlist('operacoes')
            operacoes_realizadas = {}
            descricao_operacoes = []

            if 'media' in operacoes_escolhidas:
                operacoes_realizadas['media'] = media(lista_numeros)
                descricao_operacoes.append('Média')
            if 'moda' in operacoes_escolhidas:
                operacoes_realizadas['moda'] = moda(lista_numeros)
                descricao_operacoes.append('Moda')
            if 'mediana' in operacoes_escolhidas:
                operacoes_realizadas['mediana'] = mediana(lista_numeros)
                descricao_operacoes.append('Mediana')
            if 'desvio' in operacoes_escolhidas:
                operacoes_realizadas['desvio'] = desvio_padrao(lista_numeros)
                descricao_operacoes.append('Desvio Padrão')

            if not operacoes_escolhidas:
                operacoes_realizadas['media'] = media(lista_numeros)
                operacoes_realizadas['moda'] = moda(lista_numeros)
                operacoes_realizadas['mediana'] = mediana(lista_numeros)
                operacoes_realizadas['desvio'] = desvio_padrao(lista_numeros)
                descricao_operacoes = ['Todas as operações']

            data = datetime.datetime.now().strftime('%d/%m/%Y %H:%M:%S')

            salvar_log_e_historico(nome, data, operacoes_realizadas, lista_numeros, descricao_operacoes)

            resultado = {
                "nome": nome,
                "data": data,
                "lista": lista_numeros,
                "operacao": operacoes_realizadas
            }

            # Atualiza a lista na sessão para futuras operações com a mesma lista
            session['lista'] = lista_numeros

            return render_template('resultado.html', resultado=resultado)

        except Exception as e:
            return render_template("erro.html", mensagem="Erro: " + str(e))

    # GET: apenas exibe o formulário
    return render_template('nova_lista.html', nome=nome)



if __name__ == '__main__':
    app.run(debug=True)