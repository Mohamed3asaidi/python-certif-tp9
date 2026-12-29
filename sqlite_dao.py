import sqlite3
from dao import BoutiqueDAO


class SQLiteDAO(BoutiqueDAO):
    def __init__(self, chemin='boutique.db'):
        connexion = sqlite3.connect(chemin)
        try:
            connexion.executescript('''
                CREATE TABLE IF NOT EXISTS produits (
                    id INTEGER PRIMARY KEY AUTOINCREMENT, nom TEXT NOT NULL, prix REAL NOT NULL CHECK(prix >= 0));
                CREATE TABLE IF NOT EXISTS clients (
                    id INTEGER PRIMARY KEY AUTOINCREMENT, nom TEXT NOT NULL, email TEXT NOT NULL UNIQUE);
            ''')
        except Exception:
            connexion.close()
            raise
        super().__init__(connexion)
