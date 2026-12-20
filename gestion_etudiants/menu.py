# menu.py - Menu principal et boucle de l'application (partie 10)

from etudiants import (
    ajouter_etudiant,
    afficher_etudiants,
    afficher_filieres,
    rechercher_etudiant,
    afficher_par_indice,
    verifier_appartenance,
)
from notes import enregistrer_notes, generer_bulletin
from statistiques import statistiques_classe


def afficher_menu():
    print("\n========================================")
    print("          GESTION DES ETUDIANTS")
    print("========================================")
    print("1. Enregistrer un étudiant")
    print("2. Afficher les étudiants")
    print("3. Quitter")
    print("4. Afficher les filières")
    print("5. Rechercher un étudiant")
    print("6. Afficher un étudiant par indice")
    print("7. Vérifier si un étudiant appartient à la liste")
    print("8. Enregistrer les notes d'un étudiant")
    print("9. Générer le bulletin d'un étudiant")
    print("10. Afficher les statistiques de la classe")
    print("========================================")


def lancer():
    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()

        if choix == "1":
            ajouter_etudiant()
        elif choix == "2":
            afficher_etudiants()
        elif choix == "3":
            print("Merci d'avoir utilisé le programme !")
            break
        elif choix == "4":
            afficher_filieres()
        elif choix == "5":
            rechercher_etudiant()
        elif choix == "6":
            afficher_par_indice()
        elif choix == "7":
            verifier_appartenance()
        elif choix == "8":
            enregistrer_notes()
        elif choix == "9":
            generer_bulletin()
        elif choix == "10":
            statistiques_classe()
        else:
            print("Choix invalide. Veuillez réessayer.")