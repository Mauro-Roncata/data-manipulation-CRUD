import csv

#  Função principal que executa o menu interativo do programa.
#  Fica em um loop contínuo até que o usuário escolha a opção de sair.
def main():
    while True:
        print("\n--- Menu ---")
        print("1. Listar Usuários")
        print("2. Adicionar Usuário")
        print("3. Editar Usuário")
        print("4. Deletar Usuário")
        print("5. Buscar Usuário")
        print("0. Sair")
        
        choice = input("Escolha uma opção: ")
        
        if choice == '1':
            from operations.read import read_csv
            read_csv()
        elif choice == '2':
            from operations.create import add_user
            add_user()
        elif choice == '3':
            from operations.update import edit_user
            edit_user()
        elif choice == '4':
            from operations.delete import delete_user
            delete_user()
        elif choice == '5':
            from operations.search import search_user
            search_user()
        elif choice == '0':
            print("Saindo...")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()            

    

    