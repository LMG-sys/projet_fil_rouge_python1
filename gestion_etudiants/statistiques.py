# statistiques.py - Statistiques de la classe (partie 10)

from etudiants import etudiants
from notes import calculer_moyenne, SEUIL_ADMISSION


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