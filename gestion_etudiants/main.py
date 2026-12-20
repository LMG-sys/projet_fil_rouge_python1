# main.py - Gestion des étudiants (parties 1 à 6)

etudiants = []
filieres = ("GELO", "SRT", "DevWeb")

while True:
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
    print("9. Generer le bulletin d'un etudiant")
    print("10. Afficher les statistiques de la classe")
    print("========================================")
    choix = input("Votre choix : ").strip()

    if choix == "1":
        print("\n--- NOUVEL ETUDIANT ---")
        matricule = input("Entrez le matricule : ").strip()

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

    elif choix == "2":
        print("\n--- LISTE DES ETUDIANTS ---")
        if len(etudiants) == 0:
            print("Aucun étudiant enregistré.")
        else:
            for etudiant in etudiants:
                print(f"{etudiant['matricule']} - {etudiant['nom']} {etudiant['prenom']} - {etudiant['age']} ans - {etudiant['filiere']}")

    elif choix == "3":
        print("Merci d'avoir utilisé le programme !")
        break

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

    elif choix == "7":
        recherche = input("Matricule à vérifier : ").strip()
        appartient = False
        for etudiant in etudiants:
            if etudiant["matricule"] == recherche:
                appartient = True
        if appartient:
            print("Oui, cet étudiant appartient à la liste.")
        else:
            print("Non, cet étudiant n'appartient pas à la liste.")

    elif choix == "8":
        matricule = input("Matricule de l'étudiant : ").strip()
        trouve = None
        for etudiant in etudiants:
            if etudiant["matricule"] == matricule:
                trouve = etudiant
        if trouve is None:
            print("Aucun étudiant trouvé avec ce matricule.")
        else:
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
            trouve["notes"] = notes
            moyenne = (notes["Python"] + notes["Mathématiques"] + notes["Anglais"]) / 3
            print(f"Moyenne de {trouve['prenom']} {trouve['nom']} : {moyenne:.2f}")

    elif choix == "9":
        matricule = input("Matricule de l'étudiant : ").strip()
        trouve = None
        for etudiant in etudiants:
            if etudiant["matricule"] == matricule:
                trouve = etudiant
        if trouve is None:
            print("Aucun étudiant trouvé avec ce matricule.")
        else:
            print("========================================")
            print("            BULLETIN DE NOTES")
            print("========================================")
            print(f"Matricule : {trouve['matricule']}")
            print(f"Nom       : {trouve['nom']}")
            print(f"Prénom    : {trouve['prenom']}")
            print("----------------------------------------")
            print("Matières               Notes")
            print("----------------------------------------")
            if len(trouve["notes"]) == 0:
                print("Aucune note enregistrée pour cet étudiant.")
            else:
                for matiere, note in trouve["notes"].items():
                    print(f"{matiere:<22}{note:>5}")
                moyenne = sum(trouve["notes"].values()) / len(trouve["notes"])
                print("----------------------------------------")
                print(f"Moyenne générale       {moyenne:.2f}")
                if moyenne >= 10:
                    print("Décision : ADMIS")
                else:
                    print("Décision : AJOURNE")
            print("========================================")
            
    elif choix == "10":
        evalues = [e for e in etudiants if len(e["notes"]) > 0]
        moyennes = [(e, sum(e["notes"].values()) / len(e["notes"])) for e in evalues]
        print("========================================")
        print("        STATISTIQUES DE LA CLASSE")
        print("========================================")
        print(f"Nombre d'étudiants : {len(etudiants)}")
        print(f"Étudiants évalués : {len(evalues)}")
        if len(moyennes) == 0:
            print("Aucune note enregistrée, statistiques impossibles.")
        else:
            admis = [m for m in moyennes if m[1] >= 10]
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
    else:
        print("Choix invalide. Veuillez réessayer.")