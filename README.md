# TP2 – Les listes chaînées (Python)

Projet réalisé dans le cadre du cours d'Algorithmique 2 (2ALG) à HESIAS.

- **Auteur** : Seynabou FALL
- **Formation** : B2 TSSR
- **Enseignant** : Léo Senghor
- **Année universitaire** : 2026–2027

## Description

Implémentation d'une **liste simplement chaînée** en Python, avec deux classes :

- `Noeud` : un maillon (une valeur et une référence vers le maillon suivant) ;
- `ListeChainee` : la liste, qui mémorise la tête et offre les opérations.

Aucune liste Python native n'est utilisée pour stocker les maillons : seules les références `suivant` les relient.

## Fonctionnalités

| Méthode | Rôle |
|---|---|
| `creer(*valeurs)` | Crée la liste à partir de plusieurs valeurs |
| `afficher()` | Affiche les éléments dans l'ordre de parcours |
| `inserer_debut(valeur)` | Insère un élément en tête |
| `inserer_fin(valeur)` | Insère un élément en fin de liste |
| `inserer_apres(cible, valeur)` | Insère un élément après une valeur donnée |
| `rechercher(valeur)` | Retourne l'indice de la valeur, ou -1 |
| `supprimer(valeur)` | Supprime le premier maillon contenant la valeur |
| `modifier(ancienne, nouvelle)` | Remplace la valeur d'un maillon |
| `taille()` | Retourne le nombre de maillons |

## Exécution

Python 3 est nécessaire.

```
python liste_chainee.py
```

Le programme teste les opérations de l'exercice 3 (liste de départ : 14, 28, 35, 42).

## Résultat attendu

```
Liste initiale :
14 -> 28 -> 35 -> 42 -> None

Après insertion de 7 en tête :
7 -> 14 -> 28 -> 35 -> 42 -> None

Après ajout de 56 en fin :
7 -> 14 -> 28 -> 35 -> 42 -> 56 -> None

Après insertion de 21 entre 14 et 28 :
7 -> 14 -> 21 -> 28 -> 35 -> 42 -> 56 -> None

Position (indice) de 35 : 4

Après suppression de 28 :
7 -> 14 -> 21 -> 35 -> 42 -> 56 -> None

Après remplacement de 42 par 49 :
7 -> 14 -> 21 -> 35 -> 49 -> 56 -> None

Nombre de maillons : 6
```

## Fichiers

- `liste_chainee.py` : le programme
- `README.md` : cette présentation
