[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/DdjeMadY)
[![Open in Visual Studio Code](https://classroom.github.com/assets/open-in-vscode-2e0aaae1b6195c2367325f4f02e2d04e9abb55f0b24a779b69b11b9e10269abc.svg)](https://classroom.github.com/online_ide?assignment_repo_id=19952851&assignment_repo_type=AssignmentRepo)

## 📑 SUMÁRIO

1. 📦 [Tutorial](#-tutorial)
2. 🖼️ [Fotos do sistema](#%EF%B8%8F-fotos-do-sistema)
3. 📊 [Tema: Calculadora de Estatísticas de Dados](#-tema-calculadora-de-estatísticas-de-dados)
4. 👥 [Discentes](#-discentes)


# 📦 TUTORIAL 

Para que a calculadora funcione corretamente, você precisa seguir os seguintes passos para a instalação de um ambiente virtual Python.

1. Clone este projeto em sua máquina
2. Instale o ambiente virtual na pasta `📁 projeto-final-grupo-4-ilp/`, no terminal *bash*:
	```bash
		python -m venv venv
	```
3. Ative o ambiente no *bash*:
	```bash
		source venv/Scripts/activate
	```
4. Instale as pendências:
	```bash
	pip install -r requirements.txt
	```

Logo, você deve criar um arquivo chamado `.env`, ele é importante para realizar **sessões de usuário** com o Flask.

### 🗝️ Chave secreta
Entre na pasta `📁 calculadora`. Você deve criar um arquivo chamado `.env`, ele é importante para realizar **sessões de usuário** com o Flask. 

No arquivo `.env`, escreva:
```
# exemplo
SECRET_KEY="coloque_sua_chave_aqui"
```
1. Para criar sua chave, digite no terminal o comando:
	```bash
	python -c "import secrets; print(secrets.token_hex(32))"
	```
	1.1 Vai gerar algo parecido com isso:
	```b7a84f30a4d54783cdb50b597b8c7a267b94c2c40cf5f71102f7e8e6d7c541df```
	- Edite sua SECRET_KEY


Após isso, pelo terminal, execute o projeto:
```bash
	py app.py
```

Desse modo, o terminal deve lhe fornecer um link como este: 
* Running on http://127.0.0.1:5000 


# 🖼️ Fotos do sistema

Tema: Calculadora estatística

1. Tela inicial\
   ![alt text](images/ft1.png)
2. Tela de resultados\
   ![alt text](images/ftresultado.png)
3. Tela de calcular com a mesma lista\
    ![alt text](images/ft3.png)
4. Tela de criar/calcular uma nova lista\
 ![alt text](images/ft4.png)
5. Tela de erro\
 ![alt text](images/ft5.png)
6. Exibir histórico 
	![alt text](images/ft6.png)
___

### 📊 Tema: Calculadora de Estatísticas de Dados

- **Descrição:** Implementar uma calculadora que ACEITE UMA LISTA DE NÚMEROS e calcule estatísticas básicas.

- **Funcionalidades (50 pontos):**
	1. Criar um arquivo de log com as operações realizadas, o resultado e data/hora (10 pontos).
	2. Implementação de uma função para gerar números aleatórios para testar as funcionalidades (10 pontos).
	3. Cálculo de média, mediana, moda e desvio padrão (20 pontos).
	4. Exibir um resumo dos dados em tela a partir dos registros em arquivo de texto (10 pontos).

### 👥 Discentes 
Maria Poliana Pinheiro de Paiva\
Matheus Eduardo da Silva Carneiro\
Jonathan Freire Bezerra \
Joannesberg Campos da Costa


