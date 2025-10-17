import pandas as pd

def main():
    # Lire les données CSV
    df = pd.read_csv("capital_produit.csv", sep=",", encoding="utf-8")

    # Nettoyer la colonne 'capital_produit' :
    # - Remplacer les virgules par des points
    # - Convertir en float
    df["capital_produit"] = df["capital_produit"].astype(str).str.replace(",", ".").astype(float)

    # Calcul du chiffre d'affaires total
    total_ca = df["capital_produit"].sum()

    # Affichage du total
    print(f"Chiffre d'affaires total calculé : {total_ca:.2f} €")

    # Écriture du résultat pour Kestra
    with open("result_ca.txt", "w") as f:
        if round(total_ca, 2) == 70568.60:
            f.write("OK: Le chiffre d'affaires total est cohérent (70 568.60 €)")
        else:
            f.write(f"ERREUR: Total incohérent ({total_ca:.2f} € au lieu de 70 568.60 €)")

if __name__ == "__main__":
    main()
