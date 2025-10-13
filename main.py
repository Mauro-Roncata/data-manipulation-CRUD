import csv


ARQ = 'datacsv/dados.csv'
def read_csv():
    print ("\n --- Lista de Usuários ---")
    try:
        with open(ARQ, mode='r', newline='') as file:
            reader = csv.reader(file)
            header = next(reader)  # Lê o cabeçalho
            print(header)
            print('\n---Dados---')
            for row in reader:
                print(row)
    except FileNotFoundError:
        print("Arquivo não encontrado.")

def main():
    while True:
        print("\n--- Menu ---")
        print("1. Listar Usuários")
        print("2. Adicionar Usuário")
        print("3. Editar Usuário")
        print("4. Deletar Usuário(em construção)")
        print("0. Sair")
        
        choice = input("Escolha uma opção: ")
        
        if choice == '1':
            read_csv()
        elif choice == '2':
            from operations.create import add_user
            add_user()
        elif choice == '3':
            from operations.update import edit_user
            edit_user()
        elif choice == '0':
            print("Saindo...")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
    
    

    