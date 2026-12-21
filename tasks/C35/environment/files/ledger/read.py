import csv
from decimal import Decimal

def records(path):
    with open(path,encoding='utf-8-sig',newline='') as stream:
        for row in csv.DictReader(stream):
            yield dict(data=row['data'],categoria=row['categoria'].strip(),importo=Decimal(row['importo']),stato=row['stato'].strip())
