import csv

with open("oceny.csv", "w", newline="", encoding="utf8") as plik:
    oceny = csv.writer(plik)
    oceny.writerow(["przedmiot, ocena"])
    oceny.writerows([["Mat", 2], ["Pol", 3], ["Fiz", 6]])


with open("oceny.csv", "r", newline="", encoding="utf8") as plik:
    owoc = csv.reader(plik)
    for wiersz in owoc:
        print(wiersz)