from abc import ABC, abstractmethod

class Convertisseur(ABC):
    @abstractmethod
    def convertir(self, contenu: str) -> str:
        pass

