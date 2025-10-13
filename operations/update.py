import csv

CSV_FILE = 'datacsv/dados.csv'

#  Busca um usuário pelo CPF e permite a alteração do seu nome e e-mail.
# O processo consiste em ler todo o arquivo, alterar a linha em memória e reescrever o arquivo.
def edit_user():
    print("\n--- Editar Usuário ---")
    cpf_alvo = input("Digite o CPF do usuário que deseja editar: ")

    try:
        with open(CSV_FILE, mode='r', newline='', encoding='utf-8') as file:
            reader = csv.reader(file)
            dados = list(reader)

        # Variáveis para encontrar o usuário e guardar a posição dele
        usuario_encontrado = False
        indice_usuario = -1

        for i, linha in enumerate(dados[1:]):
            if linha[2] == cpf_alvo:
                usuario_encontrado = True
                indice_usuario = i + 1  # +1 para compensar o cabeçalho
                break
        
        # Se o usuário foi encontrado, solicita os novos dados
        if usuario_encontrado:
            print(f"Usuário encontrado: {dados[indice_usuario]}")
            novo_nome = input("Novo Nome (deixe em branco para manter o atual): ")
            novo_email = input("Novo Email (deixe em branco para manter o atual): ")

        # Atualiza os dados se novos valores forem fornecidos
            if novo_nome:
                dados[indice_usuario][1] = novo_nome
            if novo_email:
                dados[indice_usuario][3] = novo_email

            with open(CSV_FILE, mode='w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerows(dados)

            print("Usuário atualizado com sucesso!")
        else:
            print(f"\nUsuário com o CPF '{cpf_alvo}' não encontrado.")
        
    except FileNotFoundError:
        print("Arquivo não encontrado.")
