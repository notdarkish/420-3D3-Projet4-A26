import csv
import io
import xml.etree.ElementTree as ET
import xml.dom.minidom
from convertisseurs.base import Convertisseur


class CsvVersXml(Convertisseur):
    def convertir(self, contenu: str) -> str:
        lecteur = csv.DictReader(io.StringIO(contenu))
        racine = ET.Element("donnees")
        for ligne in lecteur:
            enregistrement = ET.SubElement(racine, "enregistrement")
            for cle, valeur in ligne.items():
                enfant = ET.SubElement(enregistrement, cle)
                enfant.text = valeur
        brut = ET.tostring(racine, encoding="unicode")
        return xml.dom.minidom.parseString(brut).toprettyxml(indent="  ")