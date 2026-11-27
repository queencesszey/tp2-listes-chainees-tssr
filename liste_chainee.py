#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
HESIAS - Algorithmique 2 (2ALG) - DWWM / TSSR
TP2 : Les listes chaînées - Exercice 4

Liste simplement chaînée implémentée avec deux classes :
    - Noeud          : un maillon (valeur + référence vers le suivant)
    - ListeChainee   : la structure qui mémorise la tête et offre les opérations

Contrainte respectée : aucune liste Python native ([]) n'est utilisée pour
stocker les maillons. Seules les références 'suivant' relient les éléments.
"""


class Noeud:
    """Un maillon de la liste : une valeur + une référence vers le suivant."""

    def __init__(self, valeur):
        self.valeur = valeur      # la donnée stockée dans le maillon
        self.suivant = None       # référence vers le maillon suivant (None = fin)


class ListeChainee:
    """Liste simplement chaînée. Elle ne mémorise que la TÊTE."""

    def __init__(self):
        self.tete = None          # liste vide au départ

    # ------------------------------------------------------------------
    # 1) CRÉATION
    # ------------------------------------------------------------------
    def creer(self, *valeurs):
        """Crée la liste à partir de plusieurs valeurs (ordre conservé)."""
        for v in valeurs:
            self.inserer_fin(v)

    # ------------------------------------------------------------------
    # 2) AFFICHAGE
    # ------------------------------------------------------------------
    def afficher(self):
        """Affiche les éléments dans leur ordre de parcours."""
        texte = ""
        courant = self.tete
        while courant is not None:
            texte += f"{courant.valeur} -> "
            courant = courant.suivant
        print(texte + "None")

    # ------------------------------------------------------------------
    # 3) INSERTIONS
    # ------------------------------------------------------------------
    def inserer_debut(self, valeur):
        """Insère un élément en tête de liste (coût O(1))."""
        nouveau = Noeud(valeur)
        nouveau.suivant = self.tete   # le nouveau pointe vers l'ancienne tête
        self.tete = nouveau           # le nouveau devient la tête

    def inserer_fin(self, valeur):
        """Insère un élément en fin de liste (coût O(n))."""
        nouveau = Noeud(valeur)
        if self.tete is None:         # liste vide : le nouveau est la tête
            self.tete = nouveau
            return
        courant = self.tete
        while courant.suivant is not None:   # on s'arrête SUR le dernier maillon
            courant = courant.suivant
        courant.suivant = nouveau

    def inserer_apres(self, cible, valeur):
        """Insère 'valeur' juste après le maillon contenant 'cible'.

        Retourne True si l'insertion a eu lieu, False si 'cible' est absente.
        """
        courant = self.tete
        while courant is not None and courant.valeur != cible:
            courant = courant.suivant
        if courant is None:           # cible introuvable
            return False
        nouveau = Noeud(valeur)
        nouveau.suivant = courant.suivant   # 1) le nouveau connaît la suite
        courant.suivant = nouveau           # 2) le précédent pointe sur le nouveau
        return True

    # ------------------------------------------------------------------
    # 4) RECHERCHE
    # ------------------------------------------------------------------
    def rechercher(self, valeur):
        """Retourne l'indice (à partir de 0) de la valeur, ou -1 si absente."""
        courant = self.tete
        indice = 0
        while courant is not None:
            if courant.valeur == valeur:
                return indice
            courant = courant.suivant
            indice += 1
        return -1

    # ------------------------------------------------------------------
    # 5) SUPPRESSION
    # ------------------------------------------------------------------
    def supprimer(self, valeur):
        """Supprime le premier maillon contenant 'valeur'.

        Retourne True si la suppression a eu lieu, False sinon.
        """
        courant = self.tete
        precedent = None
        while courant is not None and courant.valeur != valeur:
            precedent = courant
            courant = courant.suivant
        if courant is None:           # valeur introuvable
            return False
        if precedent is None:         # cas particulier : on supprime la tête
            self.tete = courant.suivant
        else:                         # cas général : le précédent "saute" le maillon
            precedent.suivant = courant.suivant
        return True

    # ------------------------------------------------------------------
    # 6) MODIFICATION
    # ------------------------------------------------------------------
    def modifier(self, ancienne, nouvelle):
        """Remplace la valeur du premier maillon contenant 'ancienne'.

        Seule la donnée change : aucune référence n'est modifiée.
        """
        courant = self.tete
        while courant is not None:
            if courant.valeur == ancienne:
                courant.valeur = nouvelle
                return True
            courant = courant.suivant
        return False

    # ------------------------------------------------------------------
    # BONUS : taille de la liste
    # ------------------------------------------------------------------
    def taille(self):
        """Retourne le nombre de maillons de la liste."""
        n = 0
        courant = self.tete
        while courant is not None:
            n += 1
            courant = courant.suivant
        return n


# ======================================================================
# PROGRAMME DE TEST (valeurs de l'exercice 3)
# ======================================================================
if __name__ == "__main__":
    L = ListeChainee()
    L.creer(14, 28, 35, 42)
    print("Liste initiale :")
    L.afficher()

    L.inserer_debut(7)
    print("\nAprès insertion de 7 en tête :")
    L.afficher()

    L.inserer_fin(56)
    print("\nAprès ajout de 56 en fin :")
    L.afficher()

    L.inserer_apres(14, 21)
    print("\nAprès insertion de 21 entre 14 et 28 :")
    L.afficher()

    print("\nPosition (indice) de 35 :", L.rechercher(35))

    L.supprimer(28)
    print("\nAprès suppression de 28 :")
    L.afficher()

    L.modifier(42, 49)
    print("\nAprès remplacement de 42 par 49 :")
    L.afficher()

    print("\nNombre de maillons :", L.taille())
