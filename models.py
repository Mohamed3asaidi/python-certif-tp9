from dataclasses import dataclass


@dataclass
class Produit:
    id: int
    nom: str
    prix: float

    def __str__(self):
        return f'Produit #{self.id} — {self.nom} : {self.prix:.2f} €'


@dataclass
class Client:
    id: int
    nom: str
    email: str

    def __str__(self):
        return f'Client #{self.id} — {self.nom} ({self.email})'
