import sqlite3
import tempfile
import unittest
from pathlib import Path
from sqlite_dao import SQLiteDAO
from mysql_dao import MySQLDAO


class TestBoutique(unittest.TestCase):
    def setUp(self):
        dossier = tempfile.TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        self.dao = SQLiteDAO(str(Path(dossier.name) / 'test.db'))
        self.addCleanup(self.dao.fermer)

    def test_operations(self):
        identifiant = self.dao.ajouter_produit('Clavier', 89.99)
        self.dao.ajouter_client('Alice', 'alice@example.com')
        self.assertEqual(self.dao.lister_produits()[0].id, identifiant)
        self.assertEqual(self.dao.lister_clients()[0].nom, 'Alice')
        self.assertEqual(self.dao.rechercher_client('alice@example.com').nom, 'Alice')
        self.assertIsNone(self.dao.rechercher_client('absent@example.com'))
        self.assertTrue(self.dao.modifier_prix(identifiant, 79.99))
        self.assertEqual(self.dao.lister_produits()[0].prix, 79.99)

    def test_validation_et_rollback(self):
        with self.assertRaises(ValueError):
            self.dao.ajouter_produit('A', -1)
        self.dao.ajouter_client('Alice', 'a@example.com')
        with self.assertRaises(sqlite3.IntegrityError):
            self.dao.ajouter_client('Autre', 'a@example.com')
        self.assertEqual(len(self.dao.lister_clients()), 1)

    def test_parametres(self):
        self.dao.ajouter_client("O'Brien", "x' OR 1=1 --")
        self.assertIsNone(self.dao.rechercher_client("' OR 1=1 --"))
        self.assertEqual(self.dao.rechercher_client("x' OR 1=1 --").nom, "O'Brien")

    def test_interface(self):
        for nom in ('ajouter_produit', 'ajouter_client', 'lister_produits', 'lister_clients',
                    'rechercher_client', 'modifier_prix'):
            self.assertTrue(callable(getattr(SQLiteDAO, nom)))
            self.assertTrue(callable(getattr(MySQLDAO, nom)))
        self.assertEqual(MySQLDAO.placeholder, '%s')


if __name__ == '__main__':
    unittest.main()
