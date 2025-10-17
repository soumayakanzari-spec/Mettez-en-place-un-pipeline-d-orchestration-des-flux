import pandas as pd
import sys

def main():
    df = pd.read_csv("erp_millesime.csv")
    nb_millesime = len(df)
        # Affichage du total
    print(f"Nombre de vins millésimes : {nb_millesime:.2f} €")



    # Écriture du résultat pour Kestra
    with open("result_zscore.txt", "w") as f:
        if nb_millesime != 30:
            f.write(f"[INFO] Nombre de vins millésimes inattendu : {nb_millesime:.2f} (attendu : 30)")
        else:
            f.write(f"[OK] Nombre de vins millésimes: {nb_millesime:.2f}")
    

if __name__ == "__main__":
    main()





