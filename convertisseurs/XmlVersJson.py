import json
import xml.etree.ElementTree as ET
from convertisseurs.base import Convertisseur


class XmlVersJson(Convertisseur):
    def convertir(self, contenu: str) -> str:
        racine = ET.fromstring(contenu)
        donnees = []
        for enr in racine:
            donnees.append({e.tag: e.text for e in enr})
        return json.dumps(donnees, ensure_ascii=False, indent=2)