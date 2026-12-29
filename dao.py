"""Interface commune et requêtes paramétrées pour la boutique."""
from contextlib import closing
import math
from models import Produit, Client


class BoutiqueDAO:
    placeholder = '?'

    def __init__(self, connexion):
        self.connexion = connexion

    def _ecrire(self, sql, valeurs):
        try:
            with closing(self.connexion.cursor()) as curseur:
                curseur.execute(sql.replace('?', self.placeholder), valeurs)
                identifiant = curseur.lastrowid
                lignes = curseur.rowcount
            self.connexion.commit()
            return identifiant, lignes
        except Exception:
            self.connexion.rollback()
            raise

    def _lire(self, sql, valeurs=()):
        with closing(self.connexion.cursor()) as curseur:
            curseur.execute(sql.replace('?', self.placeholder), valeurs)
            return curseur.fetchall()

    @staticmethod
    def _prix(prix):
        if isinstance(prix, bool) or not isinstance(prix, (int, float)) or not math.isfinite(prix) or prix < 0:
            raise ValueError('Prix invalide.')
        return prix

    @staticmethod
    def _texte(texte):
        if not isinstance(texte, str) or not texte.strip():
            raise ValueError('Champ obligatoire.')
        return texte.strip()

    def ajouter_produit(self, nom, prix):
        identifiant, _ = self._ecrire('INSERT INTO produits (nom, prix) VALUES (?, ?)',
                                      (self._texte(nom), self._prix(prix)))
        return identifiant

    def ajouter_client(self, nom, email):
        identifiant, _ = self._ecrire('INSERT INTO clients (nom, email) VALUES (?, ?)',
                                      (self._texte(nom), self._texte(email)))
        return identifiant

    def lister_produits(self):
        return [Produit(int(i), n, float(p)) for i, n, p in self._lire('SELECT id, nom, prix FROM produits ORDER BY id')]

    def lister_clients(self):
        return [Client(int(i), n, e) for i, n, e in self._lire('SELECT id, nom, email FROM clients ORDER BY id')]

    def rechercher_client(self, email):
        lignes = self._lire('SELECT id, nom, email FROM clients WHERE email = ?', (self._texte(email),))
        return Client(*lignes[0]) if lignes else None

    def modifier_prix(self, identifiant, prix):
        _, lignes = self._ecrire('UPDATE produits SET prix = ? WHERE id = ?', (self._prix(prix), identifiant))
        return lignes > 0

    def fermer(self):
        self.connexion.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        self.fermer()
        return False
