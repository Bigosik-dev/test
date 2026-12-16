import csv

with open("oceny.csv", "w", newline="", encoding="utf8") as plik:
    oceny = csv.writer(plik)
    oceny.writerow(["przedmiot", "ocena"])
    oceny.writerows([["Mat", 2], ["Pol", 3], ["Fiz", 6]])


with open("oceny.csv", "r", newline="", encoding="utf8") as plik:
    oceny = csv.reader(plik)
    suma = 0
    ilosc = 0
    for wiersz in csv.DictReader(plik):
        ilosc += 1
        suma += int(wiersz["ocena"])

    print("Średnia:", suma/ilosc)