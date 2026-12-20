# etudiants.py - Gestion de la liste des étudiants (partie 10)

etudiants = []
filieres = ("GELO", "SRT", "DevWeb")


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