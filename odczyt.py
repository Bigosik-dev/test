import xml.etree.ElementTree as XML

filmy = XML.Element("filmy")
film = XML.SubElement(filmy, "film", rok="1999")
film.text = "MAtric"
film = XML.SubElement(filmy, "film", rok="1999")
film.text = "MAtric"
film = XML.SubElement(filmy, "film", rok="2002")
film.text = "MAtric"
XML.ElementTree(filmy).write("filmy.xml", encoding="utf8")

dane = XML.parse("filmy.xml").getroot().findall("film")

for film in dane:
    if int(film.attrib["rok"]) > 2000:
        print(film.text)