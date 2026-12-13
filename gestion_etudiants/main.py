# main.py - Gestion des étudiants (Partie 1 et 2)

etudiants = []
filieres = ("GELO", "SRT", "DevWeb")

while True:
    print("\n========================================")
    print("          GESTION DES ETUDIANTS")
    print("========================================")
    print("1. Enregistrer un étudiant")
    print("2. Afficher les étudiants")
    print("3. Quitter")
    print("4. Afficher les filieres")
    print("5. Rechercher un etudiant")
    print("6. Afficher un etudiant par indice")
    print("========================================")
    choix = input("Votre choix : ").strip()


    if choix == "1":
        print("\n--- NOUVEL ETUDIANT ---")
        matricule = input("Entrez le matricule : ").strip()

        # Vérifier que le matricule n'existe pas déjà
        doublon = False
        for etudiant in etudiants:
            if etudiant["matricule"] == matricule:
                doublon = True

        if doublon:
            print("Erreur : ce matricule existe déjà !")
        else:
            nom = input("Entrez le nom : ").strip()
            prenom = input("Entrez le prénom : ").strip()
            age_saisi = input("Entrez l'âge : ").strip()
            filiere = input("Entrez la filière (GELO, SRT, DevWeb) : ").strip()

            if not age_saisi.isdigit():
                print("Erreur : l'âge doit être un nombre entier.")
            elif int(age_saisi) < 16:
                print("Erreur : l'âge doit être supérieur ou égal à 16 ans.")
            elif filiere not in filieres:
                print("Erreur : filière inconnue.")
            else:
                age = int(age_saisi)
                nouvel_etudiant = {
                    "matricule": matricule,
                    "nom": nom,
                    "prenom": prenom,
                    "age": age,
                    "filiere": filiere,
                    "notes": {}
                }
                etudiants.append(nouvel_etudiant)
                print(f"Succès : l'étudiant {nom} {prenom} a été enregistré !")

                print("\n========================================")
                print("          RÉSUMÉ DE L'ÉTUDIANT")
                print("========================================")
                print(f"Matricule : {matricule}")
                print(f"Nom       : {nom}")
                print(f"Prénom    : {prenom}")
                print(f"Âge       : {age} ans")
                print(f"Filière   : {filiere}")
                print("========================================")

    elif choix == "2":
        print("\n--- LISTE DES ETUDIANTS ---")
        if len(etudiants) == 0:
            print("Aucun étudiant enregistré.")
        else:
            for etudiant in etudiants:
                print(f"{etudiant['matricule']} - {etudiant['nom']} {etudiant['prenom']} - {etudiant['age']} ans - {etudiant['filiere']}")
    elif choix == "4":
        print(f"\nNombre de filières : {len(filieres)}")
        for filiere in filieres:
            print(f"- {filiere}")
    elif choix == "5":
        recherche = input("Entrez le matricule à rechercher : ").strip()
        trouve = False
        for etudiant in etudiants:
            if etudiant["matricule"] == recherche:
                trouve = True
                print(f"Matricule : {etudiant['matricule']}")
                print(f"Nom       : {etudiant['nom']}")
                print(f"Prénom    : {etudiant['prenom']}")
                print(f"Âge       : {etudiant['age']} ans")
                print(f"Filière   : {etudiant['filiere']}")
        if not trouve:
            print("Aucun étudiant trouvé avec ce matricule.")
    elif choix == "6":
        indice = input("Indice de l'étudiant dans la liste : ").strip()
        if indice.isdigit() and int(indice) < len(etudiants):
            etudiant = etudiants[int(indice)]
            print(f"Matricule : {etudiant['matricule']}")
            print(f"Nom       : {etudiant['nom']}")
            print(f"Prénom    : {etudiant['prenom']}")
            print(f"Âge       : {etudiant['age']} ans")
            print(f"Filière   : {etudiant['filiere']}")
        else:
            print("Indice invalide.")
    elif choix == "3":
        print("Merci d'avoir utilisé le programme !")
        break

    else:
         print("Choix invalide. Veuillez réessayer.") 