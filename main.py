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


    
    

    