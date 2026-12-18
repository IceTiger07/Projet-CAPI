# ADR-02 : Décisions sur les règles de validation

- **Date** : 18/12/2026
- **Statut** : proposée
- **Auteurs** : Tran David, Hollande Benjamin
- **Liens** : la table de décision du R2.md

## Contexte

Nous devons développer une application de planning poker sur 4 séances.
Le problème est de définir quelles sont les règles de validations au cours d'une partie de planning poker.

## Options envisagées

1. Médiane : On trouve un consensus qui satisfait les désaccords / le résultat peut être sous-estimé ou au contraire sur-estimé
2. Maximum : On sécurise la marge de manoeuvre / Le résultat peut ne pas représenter la réelle difficulté
3. La carte ? ne compte pas : On ne l'inclut pas dans le calcul pour valider le résultat / Une majorité de ? se fera écraser par ceux qui donne une estimation donc faussé le résultat.
4. La carte ? compte : L'avis de tous sera inclut dans le calcul du résultat / Le choix de la valeur que le ? doit prendre pour ne pas fausser le résultat.

## Décision

Nous avons retenus la médiane pour que l'estimation soit la plus consensuelle pour tous les joueurs sans trop fausser la difficulté réelle et nous avons retenus la carte ? ne compte pas car on estime que seul ceux qui ont mis une valeur sont ceux qui peuvent réellement juger la difficulté.

## Conséquences

- Positives : Le calcul est simple à coder et l'estimation sera le plus favorable.
- **Négatives** (ce que l'on accepte de perdre) : l'avis d'une partie de l'équipe peuvent être ignorer
- Ce qui nous ferait revenir sur cette décision : rien

