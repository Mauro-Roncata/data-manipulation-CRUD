import csv

ARQ = 'datacsv/dados.csv'

# Pede um nome ao usuário e busca por todas as ocorrências (parciais ou completas)
# no arquivo CSV, sem diferenciar maiúsculas de minúsculas.

def search_user():
    print("\n--- Buscar Usuário ---")
    nome_alvo = input("Digite o nome do usuário que deseja buscar: ") 

    try:
        with open(ARQ, mode='r', newline='', encoding='utf-8') as file:
            reader = csv.reader(file)
            header = next(reader)
            resultados = []

            for linha in reader:  # Pula o cabeçalho
                if linha:
                    if nome_alvo in linha[1].lower():  # Verifica se o nome está na coluna de nome
                        resultados.append(linha)
# Exibe os resultados da busca
        if resultados:
            print(f"\nUsuários encontrados com o nome '{nome_alvo}':")
            for usuario in resultados:
                print(usuario)
        else:
            print(f"\nNenhum usuário encontrado com o nome '{nome_alvo}'.")
    except FileNotFoundError:
        print("Arquivo não encontrado.")