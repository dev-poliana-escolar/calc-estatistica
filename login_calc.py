import datetime

datetime_login = datetime.datetime.now()

def insereNumeros():
    qtd_numeros = int(input("Deseja informar quantos números? "))
    for i in range (qtd_numeros):
        numeros = int(input(f"Digite o número {i+1} da sua lista: "))
        lista_numeros.append(numeros)

nome = input("Informe seu nome: ")
lista_numeros = []

executando = True
while (executando):
    try:
        iniciar = input("Deseja iniciar? (s/n): ").lower()

        if iniciar not in ["s", "n"]:
            print("Opção inválida. Tente novamente, digite 's' ou 'n'.")
            continue
        elif iniciar =="n": # Sai do primeiro while(True)  
            break

        else:
            while (True):
                insereNumeros()

                while True: # validação de op
                    op = input("Deseja informar mais números? (s/n): ")
                    if op not in ["s", "n"]:
                        print("Opção inválida. Tente novamente, digite 's' ou 'n'.")
                        continue
                    break
                if op == 'n': # Sai do while(True) interno e externo
                    executando = False
                    break
                    

        
    except ValueError:
        print("Você informou um valor inválido.")

print(lista_numeros)