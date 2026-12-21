import csv
import xml.etree.ElementTree as ET
import io
from convertisseurs.base import Convertisseur



class XmlVersCsv(Convertisseur):
    def convertir(self, contenu: str) -> str:
        racine = ET.fromstring(contenu)
        enregistrements = list(racine)
        if not enregistrements:
            return ""
        colonnes = [e.tag for e in enregistrements[0]]
        sortie = io.StringIO()
        ecrivain = csv.DictWriter(sortie, fieldnames=colonnes)
        ecrivain.writeheader()
        for enr in enregistrements:
            ecrivain.writerow({e.tag: e.text for e in enr})
        return sortie.getvalue()
