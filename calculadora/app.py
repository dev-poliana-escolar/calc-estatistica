
import datetime
import os
from flask import Flask, render_template, request, session, redirect, url_for
from dotenv import load_dotenv
from math_functions import media, moda, mediana, desvio_padrao, gerar_lista_aleatoria


load_dotenv() 

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")

### METODOS ###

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

def aplicar_operacoes(lista, operacoes_escolhidas):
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

    if not operacoes_escolhidas:
        operacoes_realizadas = {
            'media': media(lista),
            'moda': moda(lista),
            'mediana': mediana(lista),
            'desvio': desvio_padrao(lista)
        }
        descricao_operacoes = ['Todas as operações']

    return operacoes_realizadas, descricao_operacoes

def processar_formulario(request, nome):
    if all(request.form.get(x) for x in ['qtd', 'minimo', 'maximo']):
        qtd = int(request.form['qtd'])
        minimo = int(request.form['minimo'])
        maximo = int(request.form['maximo'])
        lista = gerar_lista_aleatoria(qtd, minimo, maximo)
    else:
        numeros_str = request.form['numeros']
        lista = [int(x) for x in numeros_str.split(',') if x.strip().isdigit()]

    operacoes_escolhidas = request.form.getlist('operacoes')
    operacoes, descricao = aplicar_operacoes(lista, operacoes_escolhidas)

    data = datetime.datetime.now().strftime('%d/%m/%Y %H:%M:%S')
    salvar_log_e_historico(nome, data, operacoes, lista, descricao)

    resultado = {
        "nome": nome,
        "data": data,
        "lista": lista,
        "operacao": operacoes
    }

    return resultado, lista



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

### ROTAS ###

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        try:
            nome = request.form['nome']
            session['nome'] = nome

            resultado, lista = processar_formulario(request, nome)
            session['lista'] = lista

            return render_template('resultado.html', resultado=resultado)
        except Exception as e:
            return render_template("erro.html", mensagem="Erro: " + str(e))

    return render_template('index.html')



@app.route('/nova_lista', methods=['GET', 'POST'])
def nova_lista():
    nome = session.get('nome', '')

    if request.method == 'POST':
        try:
            resultado, lista = processar_formulario(request, nome)
            session['lista'] = lista
            return render_template('resultado.html', resultado=resultado)
        except Exception as e:
            return render_template("erro.html", mensagem="Erro: " + str(e))

    return render_template('nova_lista.html', nome=nome)


@app.route('/calc_mesma_lista', methods=['POST'])
def calc_mesma_lista():
    nome = session.get('nome')
    lista = session.get('lista')

    if not nome or not lista:
        return redirect(url_for('index'))

    operacoes_escolhidas = request.form.getlist('operacoes')
    operacoes, descricao = aplicar_operacoes(lista, operacoes_escolhidas)
    data = datetime.datetime.now().strftime('%d/%m/%Y %H:%M:%S')

    salvar_log_e_historico(nome, data, operacoes, lista, descricao)

    resultado = {
        "nome": nome,
        "data": data,
        "lista": lista,
        "operacao": operacoes
    }

    return render_template("resultado.html", resultado=resultado)


@app.route('/historico')
def historico():
    nome = session.get('nome')
    if not nome:
        return redirect(url_for('index'))

    historicos = []
    try:
        with open("arquivos/historico.txt", "r", encoding="utf-8") as hist:
            conteudo = hist.read().split("\n=== Histórico de cálculos ===\n")
            for bloco in conteudo:
                  if bloco.strip().startswith(f"Usuário: {nome}"):
                    # Remove apenas a linha "usuário: ..."
                    linhas = bloco.strip().splitlines() # divide o bloco em linhas
                    linhas_sem_usuario = [linha for linha in linhas if not linha.startswith("Usuário:")]
                    bloco_limpo = "\n".join(linhas_sem_usuario)
                    historicos.append(bloco_limpo)
                    
    except FileNotFoundError:
        historicos = ["Nenhum histórico encontrado."]

    return render_template("historico.html", nome=nome, historicos=historicos)



if __name__ == '__main__':
    app.run(debug=False)