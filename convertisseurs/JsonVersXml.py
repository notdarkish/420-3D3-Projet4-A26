import json
import xml.etree.ElementTree as ET
import xml.dom.minidom
from convertisseurs.base import Convertisseur


class JsonVersXml(Convertisseur):
    def convertir(self, contenu: str) -> str:
        donnees = json.loads(contenu)
        racine = ET.Element("donnees")
        for item in donnees:
            enregistrement = ET.SubElement(racine, "enregistrement")
            for cle, valeur in item.items():
                enfant = ET.SubElement(enregistrement, cle)
                enfant.text = str(valeur)
        brut = ET.tostring(racine, encoding="unicode")
        return xml.dom.minidom.parseString(brut).toprettyxml(indent="  ")