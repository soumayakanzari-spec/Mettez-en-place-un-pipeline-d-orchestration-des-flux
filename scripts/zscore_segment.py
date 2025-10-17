# scripts/zscore_segment.py
import pandas as pd

def main():
    # Charger les données brutes
    df = pd.read_csv("erp.csv", sep=';', encoding='utf-8')
    df["price"] = df["price"].astype(str).str.replace(",", ".", regex=False) # Convertir les virgules en points pour les prix
    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df = df.dropna(subset=["price"])

    # Calcul du z-score
    mean_price = df["price"].mean()
    std_price = df["price"].std()
    df["z_score"] = (df["price"] - mean_price) / std_price

    # Classification millésime ou ordinaire
    df["type_vin"] = df["z_score"].apply(lambda z: "millesime" if z > 2 else "ordinaire")

    # Export des résultats
    df.to_csv("erp_segment.csv", index=False)
    df.to_parquet("erp_segment.parquet", index=False)


        # Export des vins ordinaires
    df_ordi = df[df["type_vin"] == "ordinaire"]
    df_ordi.to_csv("erp_ordinaire.csv", index=False)

    # Export des vins millésimes
    df_millesime = df[df["type_vin"] == "millesime"]
    df_millesime.to_csv("erp_millesime.csv", index=False)


