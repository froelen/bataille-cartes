from random import shuffle

class Carte:
    """
    Une carte d'un jeu de cartes classique.
    """

    def __init__(self, valeur: int, couleur: str):
        """
        Constructeur de la classe Carte.
        valeur : valeur de la carte (entre 2 et 14)
        couleur : famille
        args: self, valeur (int)
        """

        assert valeur >= 1 and valeur <= 14, "Valeur doit être compris entre 1 et 14 inclus (l'As)."
        assert couleur in ["coeur", "carreau", "pique", "trèfle"], "Couleur doit être \"coeur\", \"carreau\", \"pique\", ou \"trèfle\"."

        self.valeur= valeur
        self.couleur= couleur

        # Affectation automatique de figure selon valeur.
        if valeur == 14:
            self.figure= "As"
        elif valeur == 11:
            self.figure= "Vallet"
        elif valeur == 12:
            self.figure= "Dame"
        elif valeur == 13:
            self.figure= "Roi"
        else:
            self.figure= None

    def __str__(self):
        """
        Afficheur de Carte.
        args: self
        """
        if self.figure:
            return f"{self.figure} de {self.couleur}"
        return f"{self.valeur} de {self.couleur}"

    def __eq__(self, carte):
        """
        Renvoie si self à une valeur égale à carte.
        args: self, carte (de classe Carte)
        """
        if self.valeur == carte.valeur:
            return True
        return False

    def __lt__(self, carte):
        """
        Renvoie si self à une valeur inférieure à carte.
        args: self, carte (de classe Carte)
        """
        if self.valeur < carte.valeur:
            return True
        return False


class Jeu_Carte:
    """
    Classe définissant un jeu de carte par :
    - le nombre de cartes
    """

    def __init__(self, nombre: int):
        """
        Constructeur de la classe Jeu_Carte.
        nombre : 32 ou 52 cartes
        args: self, nombre (int)
        """

        assert nombre in [32, 52], "Le nombre de cartes ne peut être que 32 ou 52."
        self.nombre= nombre
        self.jeu= []

        for c in ["coeur", "carreau", "pique", "trèfle"]: # 4 boucles pour les 4 couleurs
            if self.nombre == 52:                   # SI un jeu de 52 cartes
                for v in range(2, 7):               # Création des cartes de valeur 2 à 6 inclus
                    self.jeu.append(Carte(v, c))
            for v in range(7, 15):                  # PUIS dans tous les cas, valeurs de 7 à 13 inclus
                self.jeu.append(Carte(v, c))

    def melange(self):
        """
        Mélange le jeu.
        args: self
        """
        """
        for _ in range(self.nombre+1):
            aleatoire= randint(0, self.nombre-1) # randint inclus la borne supérieure (donc 52-1 car 0 inclus)
            self.jeu.append(self.jeu[aleatoire])
            self.jeu.pop(aleatoire)
        """ # code ci-dessus désactivé car shuffle est meilleur
        shuffle(self.jeu)

    def __str__(self):
        """
        Affiche les cartes.
        args: self
        """
        for carte in self.jeu:
            print(carte)


class Bataille:
    """
    Le Jeu de Bataille.
    """

    def __init__(self, nombre):
        """
        Constructeur de Bataille.
        nombre : 32 ou 52 cartes
        args: self, nombre (int)
        """

        jeu= Jeu_Carte(nombre)
        jeu.melange()

        self.j1= jeu.jeu[:nombre//2]
        self.j2= jeu.jeu[nombre//2:]

    def __str__(self):
        """
        Affiche les jeux des joueurs.
        args: self
        """
        print("*** Joueur 1 : ***")
        for carte in self.j1:
            print(carte)

        print("*** Joueur 2 : ***")
        for carte in self.j2:
            print(carte)

    def partie(self):
        """
        Gère le déroulement de la partie.
        args: self
        """

        while len(self.j1) != 0 and len(self.j2) != 0: # tant qu'aucun des deux jeux n'est vide

            carte1= self.j1.pop(-1)
            carte2= self.j2.pop(-1)

            gagnant, pot = self.comparaisons(carte1, carte2)

            self.redistrib(gagnant, pot)

        if len(self.j1) == 0:
            print("Joueur 2 remporte la partie !")
        elif len(self.j2) == 0:
            print("Joueur 1 remporte la partie !")

    def comparaisons(self, carte1, carte2):
        """
        Compare deux cartes, renvoie le vainqueur et les cartes comparées.
        carte1 et carte2 : une carte du jeu de chaque joueur
        args: self, carte1 (de classe Carte), carte2 (de classe Carte)
        """

        if carte1.__lt__(carte2):
            print(f"J1: {carte1} < J2: {carte2}\n")
            return 2, [carte1, carte2]

        elif carte2.__lt__(carte1):
            print(f"J1: {carte1} > J2: {carte2}\n")
            return 1, [carte2, carte1]

        elif carte1.__eq__(carte2):
            print(f"J1: {carte1} = J2: {carte2}")
            print("************* BATAILLE! *************")
            return self.battle(carte1, carte2)

    def redistrib(self, gagnant: int, cartes: list):
        """
        Ajoute au jeu du gagnant indiqué la liste de cartes données (ordre aléatoire pour essayer d'éviter la répétition)
        gagant : numéro associé au gagnant
        cartes : liste de toutes les cartes gagnées
        args: self, gagnant (int), cartes (list)
        """

        shuffle(cartes)

        if gagnant == 1:
            self.j1= cartes + self.j1
        else:
            self.j2= cartes + self.j2

    def battle(self, carte1, carte2): # doit retourner gagnant et pot
        """
        Méthode de simulation de bataille. Renvoie le gagnant et toutes les cartes qu'il remporte.
        carte1 et carte2 : une carte du jeu de chaque joueur
        args: self, carte1 (de classe Carte), carte2 (de classe Carte)
        """

        if len(self.j1) == 0 or len(self.j2) == 0:  # cas de base (voir le dernier elif)
            gagnant= self.vide()
            return gagnant, [carte1, carte2]            # renvoie le gagnant, celui dont le jeu n'est pas vide

        pot1= self.j1.pop(-1)           # cartes "faces cachées"
        pot2= self.j2.pop(-1)           #

        if len(self.j1) == 0 or len(self.j2) == 0:  # 2e test pour prévenir un IndexOutOfRange au moment du tirage des new_carte
            gagnant= self.vide()
            return gagnant, [pot1, pot2, carte1, carte2]

        new_carte1= self.j1.pop(-1)     # nouvelles cartes "faces visibles"
        new_carte2= self.j2.pop(-1)     #

        gagnant, pot= self.comparaisons(new_carte1, new_carte2)

        if gagnant == 1:
            print("*** J1 remporte… pour cette fois. ***")
            return 1, pot + [pot2, pot1, carte2, carte1]

        elif gagnant == 2:
            print("*** J2 remporte… pour cette fois. ***")
            return 2, pot + [pot1, pot2, carte1, carte2]

    def vide(self):
        """
        Vérifie le perdant (jeu vide) et renvoie le numéro du gagnant.
        """
        if len(self.j1) == 0:
            return 2
        return 1



################################################################################

test = Bataille(52)
test.partie()