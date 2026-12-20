import sqlite3
import os

class Config:
    _instance = None  # mémorise l'instance unique

    def __new__(cls):

        if cls._instance is None:
            # Première fois : on crée vraiment l'objet
            cls._instance = super().__new__(cls)
            # On initialise ici, pas dans __init__
            cls._instance._initialiser()
        return cls._instance  # toutes les fois : même objet

    def _initialiser(self):
        self.dossier_upload = os.path.join(os.path.dirname(__file__), "uploads")
        os.makedirs(self.dossier_upload, exist_ok=True)
        self.connexion = sqlite3.connect("stats.db", check_same_thread=False)
        self._initialiser_tables()
        # self._charger_config() # Si vous avez fait la partie 4, décommentez cette ligne pour charger la config depuis la BD


    FORMATS_SUPPORTES = ["csv", "json", "xml", "md"]

    CONVERSIONS_DISPONIBLES = [
        ("csv", "json"),
        ("json", "csv"),
        ("csv", "xml"),
        ("xml", "csv"),
        ("json", "xml"),
        ("xml", "json"),
        ("md", "html"),
    ]

    TAILLE_MAX_OCTETS = 2 * 1024 * 1024  # 2 Mo

    def _initialiser_tables(self):
        self.connexion.execute("""
            CREATE TABLE IF NOT EXISTS stats (
                cle TEXT PRIMARY KEY,
                valeur INTEGER DEFAULT 0
            )
        """)
        self.connexion.execute("""
            INSERT OR IGNORE INTO stats (cle, valeur) VALUES ('nb_conversions', 0)
        """)
        self.connexion.commit()

    def incrementer_conversions(self):
        self.connexion.execute(
            "UPDATE stats SET valeur = valeur + 1 WHERE cle = 'nb_conversions'"
        )
        self.connexion.commit()

    def nb_conversions(self) -> int:
        curseur = self.connexion.execute(
            "SELECT valeur FROM stats WHERE cle = 'nb_conversions'"
        )
        return curseur.fetchone()[0]

