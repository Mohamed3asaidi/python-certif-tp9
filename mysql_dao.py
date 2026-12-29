from dao import BoutiqueDAO


class MySQLDAO(BoutiqueDAO):
    placeholder = '%s'

    def __init__(self, host='localhost', user='root', password='', port=3306):
        try:
            import mysql.connector
        except ImportError as erreur:
            raise RuntimeError('Installer mysql-connector-python pour utiliser MySQL.') from erreur
        connexion = mysql.connector.connect(host=host, user=user, password=password, port=port)
        try:
            curseur = connexion.cursor()
            try:
                curseur.execute('CREATE DATABASE IF NOT EXISTS boutique CHARACTER SET utf8mb4')
                curseur.execute('USE boutique')
                curseur.execute('''CREATE TABLE IF NOT EXISTS produits (
                    id INT AUTO_INCREMENT PRIMARY KEY, nom VARCHAR(255) NOT NULL,
                    prix DECIMAL(12,2) NOT NULL)''')
                curseur.execute('''CREATE TABLE IF NOT EXISTS clients (
                    id INT AUTO_INCREMENT PRIMARY KEY, nom VARCHAR(255) NOT NULL,
                    email VARCHAR(254) NOT NULL UNIQUE)''')
            finally:
                curseur.close()
            connexion.commit()
        except Exception:
            connexion.close()
            raise
        super().__init__(connexion)
