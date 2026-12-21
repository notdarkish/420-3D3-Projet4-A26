import csv
import io
import json
from convertisseurs.base import Convertisseur

class CsvVersJson(Convertisseur):
    def convertir(self, contenu: str) -> str:
        lecteur = csv.DictReader(io.StringIO(contenu))
        lignes = list(lecteur)
        return json.dumps(lignes, ensure_ascii=False, indent=2)