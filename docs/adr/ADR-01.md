# ADR-01 : Choix du langage et de l'organisation du code

- **Date** : 18/12/2026
- **Statut** : proposée
- **Auteurs** : Tran David, Hollande Benjamin
- **Liens** : <US, CA, lignes de la table de décision, issues, PR>

## Contexte

Nous devons développer une application de planning poker en 4 séances (1 mois). 
Le problème est donc le choix du langage de programmation ainsi que la répartition du code à programmer. L'application demande une interface permettant le déroulement du vote et un système de calcul pour les décisions finales.
Le binôme maîtrise les principaux langages de programmation connus (Python, Java, C++)

## Options envisagées

1. Java : Lisibilité du code et on peut localiser les erreurs facilement / le langage ne gère pas nativement JSON, il faut faire des installations de packages.
2. Python : JSON intégré via une librairie / Illisible s'il y a beaucoup de fonctions ou de classes et chercher l'erreur devient plus compliquer.

## Décision

Nous avons choisi Python uniquement car le langage gère déjà les fichiers JSON pour faciliter le travail.

## Conséquences

- Positives : Gestion de JSON facile, pipeline facile à configurer
- **Négatives** (ce que l'on accepte de perdre) : la lisibilité du code
- Ce qui nous ferait revenir sur cette décision : rien
