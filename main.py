import csv


ARQ = 'datacsv/dados.csv'
def read_csv():
    with open(ARQ, mode='r', newline='') as file:
        reader = csv.reader(file)

        header = next(reader)  # Lê o cabeçalho
        print('Cabeçalho:', header)
        print('---Dados---')
        for row in reader:
            print(row)
    
    

        

read_csv()