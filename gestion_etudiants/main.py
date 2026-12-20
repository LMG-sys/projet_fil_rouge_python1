# main.py - Gestion des étudiants (parties 1 à 9)

etudiants = []
filieres = ("GELO", "SRT", "DevWeb")
SEUIL_ADMISSION = 10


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


def trouver_etudiant(matricule):
    for etudiant in etudiants:
        if etudiant["matricule"] == matricule:
            return etudiant
    return None


def afficher_fiche(etudiant):
    print(f"Matricule : {etudiant['matricule']}")
    print(f"Nom       : {etudiant['nom']}")
    print(f"Prénom    : {etudiant['prenom']}")
    print(f"Âge       : {etudiant['age']} ans")
    print(f"Filière   : {etudiant['filiere']}")


def ajouter_etudiant():
    print("\n--- NOUVEL ETUDIANT ---")
    matricule = input("Entrez le matricule : ").strip()

    if trouver_etudiant(matricule) is not None:
        print("Erreur : ce matricule existe déjà !")
        return

    nom = input("Entrez le nom : ").strip()
    prenom = input("Entrez le prénom : ").strip()
    age_saisi = input("Entrez l'âge : ").strip()
    filiere = input("Entrez la filière (GELO, SRT, DevWeb) : ").strip()

    if not age_saisi.isdigit():
        print("Erreur : l'âge doit être un nombre entier.")
        return
    if int(age_saisi) < 16:
        print("Erreur : l'âge doit être supérieur ou égal à 16 ans.")
        return
    if filiere not in filieres:
        print("Erreur : filière inconnue.")
        return

    nouvel_etudiant = {
        "matricule": matricule,
        "nom": nom,
        "prenom": prenom,
        "age": int(age_saisi),
        "filiere": filiere,
        "notes": {}
    }
    etudiants.append(nouvel_etudiant)
    print(f"Succès : l'étudiant {nom} {prenom} a été enregistré !")


def afficher_etudiants():
    print("\n--- LISTE DES ETUDIANTS ---")
    if len(etudiants) == 0:
        print("Aucun étudiant enregistré.")
        return
    for etudiant in etudiants:
        print(f"{etudiant['matricule']} - {etudiant['nom']} {etudiant['prenom']} - {etudiant['age']} ans - {etudiant['filiere']}")


def afficher_filieres():
    print(f"\nNombre de filières : {len(filieres)}")
    for filiere in filieres:
        print(f"- {filiere}")


def rechercher_etudiant():
    recherche = input("Entrez le matricule à rechercher : ").strip()
    etudiant = trouver_etudiant(recherche)
    if etudiant is None:
        print("Aucun étudiant trouvé avec ce matricule.")
    else:
        afficher_fiche(etudiant)


def afficher_par_indice():
    saisie = input("Indice de l'étudiant dans la liste : ").strip()
    if saisie.isdigit() and int(saisie) < len(etudiants):
        afficher_fiche(etudiants[int(saisie)])
    else:
        print("Indice invalide.")


def verifier_appartenance():
    recherche = input("Matricule à vérifier : ").strip()
    if trouver_etudiant(recherche) is not None:
        print("Oui, cet étudiant appartient à la liste.")
    else:
        print("Non, cet étudiant n'appartient pas à la liste.")


def saisir_notes(etudiant):
    notes = {}
    for matiere in ("Python", "Mathématiques", "Anglais"):
        note = None
        while note is None:
            saisie = input(f"Note de {matiere} (0 à 20) : ").strip()
            try:
                valeur = float(saisie)
                if 0 <= valeur <= 20:
                    note = valeur
                else:
                    print("Erreur : la note doit être entre 0 et 20.")
            except ValueError:
                print("Erreur : saisissez un nombre.")
        notes[matiere] = note
    etudiant["notes"] = notes
    return notes


def calculer_moyenne(notes):
    if len(notes) == 0:
        return None
    return sum(notes.values()) / len(notes)


def enregistrer_notes():
    matricule = input("Matricule de l'étudiant : ").strip()
    etudiant = trouver_etudiant(matricule)
    if etudiant is None:
        print("Aucun étudiant trouvé avec ce matricule.")
        return
    notes = saisir_notes(etudiant)
    moyenne = calculer_moyenne(notes)
    print(f"Moyenne de {etudiant['prenom']} {etudiant['nom']} : {moyenne:.2f}")


def generer_bulletin():
    matricule = input("Matricule de l'étudiant : ").strip()
    etudiant = trouver_etudiant(matricule)
    if etudiant is None:
        print("Aucun étudiant trouvé avec ce matricule.")
        return

    print("========================================")
    print("            BULLETIN DE NOTES")
    print("========================================")
    print(f"Matricule : {etudiant['matricule']}")
    print(f"Nom       : {etudiant['nom']}")
    print(f"Prénom    : {etudiant['prenom']}")
    print("----------------------------------------")
    print("Matières               Notes")
    print("----------------------------------------")
    if len(etudiant["notes"]) == 0:
        print("Aucune note enregistrée pour cet étudiant.")
    else:
        for matiere, note in etudiant["notes"].items():
            print(f"{matiere:<22}{note:>5}")
        moyenne = calculer_moyenne(etudiant["notes"])
        print("----------------------------------------")
        print(f"Moyenne générale       {moyenne:.2f}")
        if moyenne >= SEUIL_ADMISSION:
            print("Décision : ADMIS")
        else:
            print("Décision : AJOURNE")
    print("========================================")


def statistiques_classe():
    evalues = [e for e in etudiants if len(e["notes"]) > 0]
    moyennes = [(e, calculer_moyenne(e["notes"])) for e in evalues]

    print("========================================")
    print("        STATISTIQUES DE LA CLASSE")
    print("========================================")
    print(f"Nombre d'étudiants : {len(etudiants)}")
    print(f"Étudiants évalués : {len(evalues)}")

    if len(moyennes) == 0:
        print("Aucune note enregistrée, statistiques impossibles.")
    else:
        admis = [m for m in moyennes if m[1] >= SEUIL_ADMISSION]
        print(f"Étudiants admis : {len(admis)}")
        print(f"Étudiants ajournés : {len(moyennes) - len(admis)}")
        somme = sum(m[1] for m in moyennes)
        print(f"Moyenne de la classe : {somme / len(moyennes):.2f}")
        print(f"Meilleure moyenne : {max(m[1] for m in moyennes):.2f}")
        print(f"Plus faible moyenne : {min(m[1] for m in moyennes):.2f}")
        print("Étudiants ayant une moyenne >= 15 :")
        for e, m in moyennes:
            if m >= 15:
                print(f"- {e['prenom']} {e['nom']} : {m:.2f}")
    print("========================================")


def main():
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


if __name__ == "__main__":
    main()