import csv
import os

CSV_FILE = "../iris-data.csv"

def read_csv(file_path=CSV_FILE):
    """Lê os dados de um arquivo CSV e retorna uma lista de dicionários."""
    data = []
    with open(file_path, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        data = list(reader)
        return []
