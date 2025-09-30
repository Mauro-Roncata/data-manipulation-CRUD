import csv

def read_csv():
    """Lê os dados de um arquivo CSV e retorna uma lista de dicionários."""
    data = []
    with open(CSV_FILE_PATH, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader()
        for row in reader:
            data.append(row)