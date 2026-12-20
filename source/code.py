"""
@file
@brief Code source du projet CAPI.

Code source permettant de générer des parties de poker planning.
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
            print("Vote invalide ! Veuillez saisir un vote valide parmi les cartes disponibles.")
            return False
        else :
            self.vote = newVote
            return True


def configuration(liste_joueurs):
    """
    @brief Configure le nombre de joueurs pour la partie en création.

    Demande le nombre de joueurs participants puis chacun leur tour, ils écrivent leur pseudo.

    @param liste_joueurs: Une liste vide pour stocker les joueurs.
    """
    nombre_joueurs = int(input("Saisir le nombre de joueur : "))
    for i in range(nombre_joueurs):
        saisirPseudo = input("Saisissez votre pseudo joueur " + str(i+1) + " : ")
        liste_joueurs.append(Joueur(saisirPseudo," "))

def charger_fichier_json(chemin_fichier):
    """
    @brief Charge un fichier json mis en paramètre et le retourne.

    @param chemin_fichier: Le chemin du fichier json à charger.
    """
    with open(chemin_fichier, 'r', encoding='utf-8') as exemple:
        contenu = json.load(exemple)
    return contenu
        

def vote_cache(liste_joueurs):
    """
    @brief Un setter pour les votes des joueurs.
    
    Chacun leur tour, les joueurs mettent leur vote et cette valeur sera stocker dans leur attribut vote. 

    @param liste_joueurs: La liste des joueurs de la partie en cours.
    """
    for joueur in liste_joueurs:
        print("Liste des cartes disponibles : " + str(liste_cartes))
        vote_valide = False
        while not vote_valide:
            messageSaisi = "Joueur " + joueur.getPseudo() + ", saississez votre vote : "
            saisirVote = str(input(messageSaisi))
            vote_valide = joueur.setVote(saisirVote)

def reinit_vote(liste_joueurs,liste_votes):
    """
    @brief Réinitialise les votes en vue d'un second tour.

    L'attribut vote de chaque joueur de la partie initialiser à vide et la liste des votes est vidée.

    @param liste_joueurs: La liste des joueurs de la partie en cours.
    @param liste_votes: La liste des votes des joueurs de la partie en cours.
    """
    for joueur in liste_joueurs:
        joueur.vote = " "
    liste_votes.clear()

def recup_vote(liste_joueurs,liste_votes):
    """
    @brief Récupère les votes des joueurs.

    Récupère la valeur de l'attribut vote de chaque objet joueur pour les mettre dans une liste de votes.

    @param liste_joueurs: La liste des joueurs de la partie en cours.
    @param liste_votes: Une liste vide pour stocker les votes des joueurs.

    @return: Retourne la liste de votes remplie.
    """
    for resultat in liste_joueurs:
        liste_votes.append(resultat.getVote())
    return liste_votes

def revelation_vote(liste_votes):
    """
    @brief Révèle les votes des joueurs.

    @param liste_votes: La liste des votes des joueurs de la partie en cours.
    """
    print("Revelation des votes: ")
    for resultat in liste_votes:
        print(resultat)
    print("Fin de la revelation des votes")

#Si ajout du cas du café, penser à modifier la doc de la fonction !
def validation_vote(liste_votes,regle,tour):
    """
    @brief Valide le résultat des votes selon la règle choisie et le numéro du tour.

    Selon la règle choisi et le nombre de tour, le programme choisi le bon cas.

    @param liste_votes: La liste des votes des joueurs de la partie en cours.
    @param regle: La règle choisie pour le premier tour.
    @param tour: Le numéro du tour actuel.

    @return: Retourne un entier : -1 si on revote, -2 si tous les votes sont "café", x si on a une valeur retenue où x est la valeur retenue.
    """
    café = True
    for i in range (0, len(liste_votes)):
        if  liste_votes[i] != "café":
            café = False
    if café:
        return -2

    match regle:
        case "strict":
            compareVote = liste_votes[0]
            for i in range (0, len(liste_votes)):
                if compareVote != liste_votes[i]:
                    return -1
            return int(compareVote)
        case "moyenne":
            if tour == 1:
                compareVote = liste_votes[0]
                for i in range (0, len(liste_votes)):
                    if compareVote != liste_votes[i]:
                        return -1
                return int(compareVote)
            elif tour == 2:
                resultat = calcul_moyenne(liste_votes)
                return resultat
                
def calcul_moyenne(liste_votes):
    """
    @brief Calcul la moyenne des votes.

    Si la moyenne obtenu est parmi les cartes, ça retourne cette moyenne directement.
    Sinon on calcule la médiane.

    @param liste_votes: La liste des votes des joueurs de la partie en cours.

    @return: Retourne le résultat après le calcul de la moyenne ou de la médiane.
    """
    nb_vote = len(liste_votes)
    resultat = 0
    for i in range (0,nb_vote):
        resultat += int(liste_votes[i])
    resultat = int(resultat/nb_vote)
    if str(resultat) in liste_cartes:
        
        return resultat

    else :
        liste_votes.sort()
        if nb_vote%2 == 1:
            index = int((nb_vote/2)-0.5)
            return int(liste_votes[index])
        if nb_vote%2 == 0:
            index = int(((nb_vote-1)/2 + (nb_vote+1)/2)/ 2)
            return int(liste_votes[index])

def enregistrer_partie(chemin_fichier, contenu):
    """
    @brief Enregistre la partie de planning poker.

    Enregistre le contenu du fichier json dans le fichier spécifié par le chemin.

    @param chemin_fichier: Le chemin du fichier dans lequel enregistrer la partie.
    @param contenu: Le contenu à enregistrer.
    """
    with open(chemin_fichier, 'w', encoding='utf-8') as exemple:
        json.dump(contenu, exemple, ensure_ascii=False, indent=1)
    print("La partie a été enregistrée. ")
    

def moteur_de_jeu(liste_joueurs,regle):
    """
    @brief Fonction qui gère la partie.

    Appel les fonctions correspondantes à tour de rôle selon le déroulé d'un planning poker.

    @param liste_joueurs: La liste des joueurs de la partie en cours.
    @param regle: La règle choisie pour le premier tour.

    """
    fichier = input("Saississez le chemin du fichier json à charger (exemple : exemples/exemple_bibliothèque.json): ")
    resultat = 0
    liste_votes = []
    contenu = charger_fichier_json(fichier)
    if "regle" in contenu:
        print("La règle choisie pour cette partie déjà commencée est : " + contenu["regle"])
        regle = contenu["regle"]
    else:
        ajouter_regle(contenu, regle)
    café = False
    for ligne in contenu["fonctionnalites"]:
        if café:
            break
        if not "estimation" in ligne:
            votevalidé = False
            i = 0
            print("Vote pour la fonctionnalité " + ligne["titre"])
            while not votevalidé : 
                i += 1
                vote_cache(liste_joueurs)
                recup_vote(liste_joueurs,liste_votes)
                revelation_vote(liste_votes)
                resultat = validation_vote(liste_votes,regle,i)
                if resultat == -2:
                    café = True
                    break
                elif resultat != -1:
                    print("Le résultat final est : " + str(resultat))
                    votevalidé = True
                    ajouter_estimation(contenu,resultat,ligne["id"])
                elif resultat == -1:
                    print("Nous allons revoter pour la fonctionnalité " + ligne["titre"])
                reinit_vote(liste_joueurs,liste_votes)
    enregistrer_partie(fichier, contenu)

def ajouter_estimation(contenu, resultat, id):
    """
    @brief Ajoute l'estimation à la fonctionnalité correspondante.

    @param contenu: Le contenu du fichier json chargé.
    @param resultat: Le résultat final de la partie de planning poker.
    @param id: L'identifiant de la fonctionnalité à laquelle ajouter l'estimation.
    """
    for fonctionnalite in contenu["fonctionnalites"]:
        if fonctionnalite["id"] == id:
            fonctionnalite["estimation"] = resultat

def ajouter_regle(contenu, regle):
    """
    @brief Ajoute la règle choisie dans le backlog.

    @param contenu: Le contenu du fichier json chargé.
    @param regle: La règle choisie pour la partie.
    """
    contenu["regle"] = regle

#Code principal
if __name__ == "__main__":
    liste_joueurs = []
    configuration(liste_joueurs)
    regle = str(input("Saississez la règle (strict ou moyenne): "))
    while regle.lower().strip() != "strict" and regle.lower().strip() != "moyenne":
        regle = str(input("Saisie incorrecte ! Veuillez ressaisir la règle correctement (strict ou moyenne): "))
    print(moteur_de_jeu(liste_joueurs,regle))
