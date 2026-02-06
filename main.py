import os
import re

DOSSIER_NARUTO = r"C:\Users\kanja\Videos\NARUTO"

for nom_fichier in os.listdir(DOSSIER_NARUTO):
    ancien_chemin = os.path.join(DOSSIER_NARUTO, nom_fichier)

    if not os.path.isfile(ancien_chemin):
        continue

    nom, extension = os.path.splitext(nom_fichier)

    # Cherche le premier nombre
    match = re.search(r'\d+', nom)

    if match:
        numero_str = match.group()
        numero_sans_zero = str(int(numero_str)) # enlève les zéros en tête

        nouveau_nom = f"{numero_sans_zero}{extension}"
        nouveau_chemin = os.path.join(DOSSIER_NARUTO, nouveau_nom)

        if ancien_chemin != nouveau_chemin:
            if not os.path.exists(nouveau_chemin):
                os.rename(ancien_chemin, nouveau_chemin)
                print(f"{nom_fichier} → {nouveau_nom}")
            else:
                print(f"Existe déjà : {nouveau_nom}")
    else:
        print(f"Aucun numéro trouvé : {nom_fichier}")