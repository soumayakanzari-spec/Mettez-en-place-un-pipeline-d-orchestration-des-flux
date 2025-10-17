import pandas as pd

def main():
    # Charger le fichier fusionné
    fusion_df = pd.read_csv('fusion_donnees.csv', sep=';', encoding='utf-8')

    nb_lignes = len(fusion_df)

    # Affichage console pour debug
    if nb_lignes == 0:
        print("ERREUR: le fichier fusionné est vide.")
    else:
        print(f"OK: le fichier fusionné contient {nb_lignes} lignes.")

    # Écriture du résultat attendu pour Kestra
    with open("result_jointure.txt", "w") as f:
        if nb_lignes + 1 == 714:
            f.write("OK: 714 lignes")
        else:
            f.write(f"ERREUR: {nb_lignes+1} lignes au lieu de 714")


