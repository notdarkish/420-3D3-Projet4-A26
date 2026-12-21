from convertisseurs.base import Convertisseur
from convertisseurs.CsvVersJson import CsvVersJson
from convertisseurs.JsonVersCsv import JsonVersCsv
from convertisseurs.CsvVersXml import CsvVersXml
from convertisseurs.XmlVersCsv import XmlVersCsv
from convertisseurs.JsonVersXml import JsonVersXml
from convertisseurs.XmlVersJson import XmlVersJson
from convertisseurs.MarkdownVersHtml import MarkdownVersHtml


class FabriqueConvertisseur:
    _convertisseurs: dict[tuple[str, str], type[Convertisseur]] = {
        ("csv", "json"): CsvVersJson,
        ("json", "csv"): JsonVersCsv,
        ("csv", "xml"):  CsvVersXml,
        ("xml", "csv"):  XmlVersCsv,
        ("json", "xml"): JsonVersXml,
        ("xml", "json"): XmlVersJson,
        ("md",  "html"): MarkdownVersHtml
    }

    @classmethod
    def creer(cls, format_source: str, format_cible: str) -> Convertisseur:
        cle = (format_source, format_cible)
        classe = cls._convertisseurs.get(cle)
        if classe is None:
            raise ValueError(f"Conversion non supportée : {format_source} → {format_cible}")
        return classe()