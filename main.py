import argparse
import os
import sqlite3
import sys
from sqlite_dao import SQLiteDAO
from mysql_dao import MySQLDAO


def ouvrir_dao(args):
    if args.base == 'sqlite':
        return SQLiteDAO(args.fichier)
    return MySQLDAO(host=os.getenv('MYSQL_HOST', 'localhost'),
                    user=os.getenv('MYSQL_USER', 'root'),
                    password=os.getenv('MYSQL_PASSWORD', ''),
                    port=int(os.getenv('MYSQL_PORT', '3306')))


def menu(dao):
    while True:
        print('\n1. Ajouter un produit\n2. Ajouter un client\n3. Lister les produits'
              '\n4. Lister les clients\n5. Rechercher un client\n6. Modifier un prix\n0. Quitter')
        choix = input('Choix : ').strip()
        try:
            if choix == '0':
                return
            if choix == '1':
                print('ID :', dao.ajouter_produit(input('Nom : '), float(input('Prix : '))))
            elif choix == '2':
                print('ID :', dao.ajouter_client(input('Nom : '), input('Email : ')))
            elif choix == '3':
                for produit in dao.lister_produits():
                    print(produit)
            elif choix == '4':
                for client in dao.lister_clients():
                    print(client)
            elif choix == '5':
                print(dao.rechercher_client(input('Email : ')) or 'Client introuvable.')
            elif choix == '6':
                modifie = dao.modifier_prix(int(input('ID produit : ')), float(input('Prix : ')))
                print('Prix modifié.' if modifie else 'Aucune ligne modifiée.')
            else:
                print('Choix invalide.')
        except ValueError as erreur:
            print('Entrée invalide :', erreur)
        except Exception as erreur:
            print('Erreur de base de données :', erreur)


def demo(dao):
    identifiant = dao.ajouter_produit('Clavier', 89.99)
    dao.ajouter_client('Alice', 'alice@example.com')
    produits = dao.lister_produits()
    print(*produits, sep='\n')
    print(*dao.lister_clients(), sep='\n')
    print('Recherche :', dao.rechercher_client('alice@example.com'))
    dao.modifier_prix(identifiant, 79.99)
    print('Après modification :', next(p for p in dao.lister_produits() if p.id == identifiant))


def main():
    parser = argparse.ArgumentParser(description='Gestion de boutique')
    parser.add_argument('--base', choices=['sqlite', 'mysql'], default='sqlite')
    parser.add_argument('--fichier', default='boutique.db')
    parser.add_argument('--demo', action='store_true', help='Insère des données de démonstration')
    args = parser.parse_args()
    try:
        with ouvrir_dao(args) as dao:
            demo(dao) if args.demo else menu(dao)
    except (EOFError, KeyboardInterrupt):
        print('\nFin du programme.')
    except Exception as erreur:
        print('Impossible de terminer la connexion ou le traitement :', erreur, file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
