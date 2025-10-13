import csv

ARQ = 'datacsv/dados.csv'

def delete_user():
    print("\n--- Excluir Usuário ---")
    cpf_alvo = input("Digite o CPF do usuário que deseja excluir: ") 
    try:
        with open(ARQ, mode='r', newline='', encoding='utf-8') as file:
            reader = csv.reader(file)
            dados = list(reader)

        dados_atualizados = [dados[0]]  # Mantém o cabeçalho
        usuario_encontrado = False

        for linha in dados[1:]:
            if linha[2] == cpf_alvo:
                usuario_encontrado = True
                print(f"Usuário com CPF '{cpf_alvo}' encontrado e será excluído.")
            else:
                dados_atualizados.append(linha)
        
        if usuario_encontrado:
            with open(ARQ, mode='w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerows(dados_atualizados)
            print("Usuário excluído com sucesso!")
        else:
            print(f"\nUsuário com o CPF '{cpf_alvo}' não encontrado.")
    except FileNotFoundError:
        print("Arquivo não encontrado.")
        