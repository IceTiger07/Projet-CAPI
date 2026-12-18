# Projet-CAPI
Concevoir et développer, en binôme, une application qui permet à une équipe de jouer une partie de planning poker.

Prérequis :
- Python 3.15+

Installation :
- (à compléter ou supprimer)

Utilisation :
- Dans le terminal, utilisez la commande `python code.py` pour lancer le programme.
- On vous demandera le nombre de joueur.
- Pour chaque joueur, entrer le pseudo.
- Sélectionner la règle pour le premier tour (Attention de bien écrire correctement la règle lettre pour lettre).
- Insérer le chemin du fichier backlog (attention au erreur).
- Enfin, le planning poker commence ! Suivez les étapes !

Format des fichiers JSON :
- format "fonctionnalites": [
  {
   "id": 
   "titre":
  }
  Si une fonctionnalité à déjà était estimé on a un champs estimation supplémentaires  "estimation"

Tests :
- Depuis la racine du dépôt, installez pytest avec `python -m pip install pytest`.
- Lancez les tests avec `python -m pytest -v tests/testunitaire.py`.
