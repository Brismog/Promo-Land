import csv
from pathlib import Path

def load_offers(): # Find the project folder and the CSV file
    file_path = Path(__file__).resolve().parent.parent / "data" / "discount_offers.csv"

    offers = [] # Open the file and read the offers from a list 
    with open(file_path, "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            offers.append(row)

    return offers
