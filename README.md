# TP 9 — Mini-projet Boutique

Gestion de produits et clients avec une interface DAO commune à SQLite et MySQL.

## SQLite

```powershell
python main.py
python main.py --base sqlite --fichier boutique.db
python -m unittest -v
```

La base et les tables SQLite sont créées automatiquement. `--demo` insère des données de démonstration dans la base choisie.

## MySQL

Installer le connecteur et disposer d’un serveur MySQL accessible. Le compte doit pouvoir créer la base `boutique` et ses tables.

```powershell
python -m pip install -r requirements.txt
$env:MYSQL_HOST = 'localhost'
$env:MYSQL_USER = 'votre_utilisateur'
$env:MYSQL_PASSWORD = 'votre_mot_de_passe'
$env:MYSQL_PORT = '3306'
python main.py --base mysql
```

Ne pas publier de mot de passe. Les tests automatisés utilisent une base SQLite temporaire et vérifient l’interface commune. Un serveur MySQL est nécessaire pour vérifier la connexion réelle.

## Structure

`models.py` contient `Produit` et `Client`. `dao.py` regroupe les requêtes paramétrées. `sqlite_dao.py` et `mysql_dao.py` initialisent leurs bases. `main.py` fournit le menu et `test_boutique.py` les tests.
