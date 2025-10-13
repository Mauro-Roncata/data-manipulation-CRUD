import csv

CSV_FILE = 'datacsv/dados.csv'

#Calcula o próximo ID disponível. Lê o arquivo, pega o ID do último usuário e retorna esse número + 1. Isso garante que os IDs sejam únicos e sequenciais.

def get_next_id():
    try:
        with open(CSV_FILE, mode='r', newline='', encoding='utf-8') as file:
            reader = csv.reader(file)
            next(reader)  # Pula o cabeçalho
            ids = [int(row[0]) for row in reader if row]  # Coleta os IDs existentes
            return max(ids) + 1 if ids else 1  # Retorna o próximo ID
    
    except FileNotFoundError:
        return 1  # Se o arquivo não existir, começa com ID 1
    
def add_user():
    print("\n--- Adicionar Usuário ---")

    name = input("Nome: ")
    cpf = input("CPF: ")
    email = input("Email: ")

# Obtém o próximo ID disponível
    user_id = get_next_id()

    new_line = [user_id, name, cpf, email]

    # Adiciona o novo usuário ao arquivo CSV
    with open(CSV_FILE, mode='a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(new_line)
    print(f"Usuário {name} adicionado com sucesso!")