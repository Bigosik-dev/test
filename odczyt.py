import xml.etree.ElementTree as ET

root = ET.Element("miasta")
miasto = ET.SubElement(root, "miasto")
miasto.text = "Warszawa"

ET.ElementTree(root).write("miasta.xml", encoding="utf-8")

wynik = ET.parse("miasta.xml").getroot()
print(wynik.find("miasto").text)