# notes.py - Saisie des notes, moyennes et bulletins (partie 10)

from etudiants import trouver_etudiant

SEUIL_ADMISSION = 10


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