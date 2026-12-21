import csv
import io
import json
from convertisseurs.base import Convertisseur


class JsonVersCsv(Convertisseur):
    def convertir(self, contenu: str) -> str:
        donnees = json.loads(contenu)
        if not donnees:
            return ""
        sortie = io.StringIO()
        ecrivain = csv.DictWriter(sortie, fieldnames=donnees[0].keys())
        ecrivain.writeheader()
        ecrivain.writerows(donnees)
        return sortie.getvalue()