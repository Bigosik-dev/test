import json
slownik = {"marka": "Fiat", "rok": 2010}

with open("uczen.json", "w", encoding="utf8") as plik:
    json.dump(slownik, plik, ensure_ascii=False, indent=4)

with open("uczen.json", "r", encoding="utf8") as plik:
    dane = json.load(plik)

print(dane.get("marka"))
    