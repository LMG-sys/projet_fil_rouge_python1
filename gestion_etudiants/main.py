
# ==========================================
# PROJET : GESTION DES ETUDIANTS
# PARTIE 1 : VARIABLES ET CONDITIONS
# ==========================================

print("======================================")
print("       GESTION DES ETUDIANTS")
print("======================================")

# Saisie des informations de l'étudiant
matricule = input("Entrez le matricule : ")
nom = input("Entrez le nom : ")
prenom = input("Entrez le prénom : ")
age = int(input("Entrez l'âge : "))
filiere = input("Entrez la filière (GELO, SRT, DevWeb) : ")

# Vérification des informations
if age >= 16:
    if filiere in ("GELO", "SRT", "DevWeb"):
        print("\nEtudiant enregistré avec succès !")

        print("\n========== INFORMATIONS ==========")
        print("Matricule :", matricule)
        print("Nom :", nom)
        print("Prénom :", prenom)
        print("Âge :", age)
        print("Filière :", filiere)
        print("==================================")
    else:
        print("Erreur : filière non valide.")
else:
    print("Erreur : l'âge doit être supérieur ou égal à 16 ans.")