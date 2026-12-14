"""
@file
@brief Code source du projet CAPI.

Code source permettant de générer des paries de poker planning.
"""
import json

liste_cartes = ["0", "1/2", "1", "2", "3", "5", "8", "13", "20", "40", "100", "?", "café"]

class Joueur:
    """
    @class Joueur
    @brief Une classe représentant un joueur.

    L'objet joueur sera représenter par son pseudo et son vote lors de la partie de jeu.
    """
    def __init__(self, pseudo, vote):
        """
        @brief Constructeur de Joueur.

        @param pseudo: Le pseudo du joueur.
        @param vote: Le vote du joueur.
        """
        self.pseudo = pseudo
        self.vote = vote

    def getPseudo(self):
        """
        @brief Un getter de l'attribut pseudo.

        @return: Retourne l'attribut pseudo.
        """
        return self.pseudo

    def getVote(self):
        """
        @brief Un getter de l'attribut vote.

        @return: Retourne l'attribut vote.
        """
        return self.vote

    def setVote(self, newVote):
        """
        @brief Un setter de l'attribut vote.

        Vérifie si le nouveau vote est valide et met à jour l'attribut vote.

        @param newVote: La nouvelle valeur du vote.
        """
        if newVote not in liste_cartes:
            raise Exception("Vote invalide !")
        else :
            self.vote = newVote


def configuration(liste_joueurs):
    """
    @brief Configure le nombre de joueurs pour la partie en création.

    Demande le nombre de joueurs participants puis chacun leur tour, ils écrivent leur pseudo.

    @param liste_joueurs: Une liste vide pour stocker les joueurs.
    """
    nombre_joueurs = int(input("Saisir le nombre de joueur : "))
    for i in range(nombre_joueurs):
        saisirPseudo = input("Saisissez votre pseudo : ")
        liste_joueurs.append(Joueur(saisirPseudo," "))

def charger_fichier_json(chemin_fichier):
    """
    @brief Charge un fichier json mis en paramètre.

    @param chemin_fichier: Le chemin du fichier json à charger.
    """
    with open(chemin_fichier, 'r', encoding='utf-8') as exemple:
        contenu = json.load(exemple)
    for ligne in contenu["fonctionnalites"]:
        if ligne["id"] == "F1":
            print(ligne["titre"])

def vote_cache(liste_joueurs):
    """
    @brief Un setter pour les votes des joueurs.
    
    Chacun leur tour, les joueurs mettent leur vote et cette valeur sera stocker dans leur attribut vote. 

    @param liste_joueurs: La liste des joueurs de la partie en cours.
    """
    for joueur in liste_joueurs:
        messageSaisi = "Joueur " + joueur.getPseudo() + ", saississez votre vote : "
        saisirVote = str(input(messageSaisi))
        joueur.setVote(saisirVote)

def reinit_vote(liste_joueurs,liste_vote):
    for joueur in liste_joueurs:
        joueur.vote = " "
    liste_vote.clear()

def recup_vote(liste_joueurs,liste_vote):
    for resultat in liste_joueurs:
        liste_vote.append(resultat.getVote())
    return liste_vote

def revelation_vote(liste_vote):
    print("Revelation des votes: ")
    for resultat in liste_vote:
        print(resultat)
    print("Fin de la revelation des votes")
    
# retourne un entier : -1 si on revote, x si on a une valeur retenue où x est la valeur retenue
def validation_vote(liste_vote,regle,tour):
    match regle:
        case "strict":
            compareVote = liste_vote[0]
            for i in range (1, len(liste_vote)):
                if compareVote != liste_vote[i]:
                    return -1
            return int(compareVote)
        case "moyenne":
            if tour == 1:
                compareVote = liste_vote[0]
                for i in range (1, len(liste_vote)):
                    if compareVote != liste_vote[i]:
                        return -1
                return int(compareVote)
            elif tour == 2:
                resultat = calcul_moyenne(liste_vote)
                return resultat
                
def calcul_moyenne(liste_vote):
    nb_vote = len(liste_vote)
    resultat = 0
    for i in range (nb_vote):
        resultat += int(liste_vote[i])
    resultat = resultat/nb_vote
    if str(resultat) in liste_cartes:
        return resultat
    else :
        liste_vote.sort()
        if nb_vote%2 == 1:
            index = int((nb_vote/2)-0.5)
            return int(liste_vote[index])
        if nb_vote%2 == 0:
            index = int(((nb_vote-1)/2 + (nb_vote+1)/2)/ 2)
            return int(liste_vote[index])

def moteur_de_jeu(liste_joueurs,regle):
    resultat = 0
    liste_vote = []
    for i in range(1,3):
        vote_cache(liste_joueurs)
        recup_vote(liste_joueurs,liste_vote)
        revelation_vote(liste_vote)
        resultat = validation_vote(liste_vote,regle,i)
        if resultat != -1 and i == 1:
            return resultat
        elif i == 2:
            break
        reinit_vote(liste_joueurs,liste_vote)
        regle = "moyenne"
    return resultat

if __name__ == "__main__":
    liste_joueurs = []
    configuration(liste_joueurs)
    charger_fichier_json('exemples/exemple_bibliothèque.json')
    print(liste_joueurs[0].getPseudo())
    regle = str(input("Saississez la règle (strict ou moyenne): "))
    while regle.lower() != "strict" and regle.lower() != "moyenne":
        regle = str(input("Saisie incorrecte ! Veuillez ressaisir la règle correctement (strict ou moyenne): "))
    print(moteur_de_jeu(liste_joueurs,regle))
