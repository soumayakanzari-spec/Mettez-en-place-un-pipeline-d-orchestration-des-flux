import pandas as pd

def main():
    # Lire les fichiers dédupliqués
    df_web = pd.read_csv("web_clean.csv")
    df_erp = pd.read_csv("erp_clean.csv")
    df_liaison = pd.read_csv("liaison_clean.csv")

    # Jointure web + liaison
    df_merge1 = pd.merge(df_web, df_liaison, left_on="sku", right_on="id_web", how="inner")

    # Jointure avec erp
    df_fusion = pd.merge(df_merge1, df_erp, on="product_id", how="inner")

    # Sauvegarde dans un fichier CSV final
    df_fusion.to_csv("fusion.csv", index=False)

if __name__ == "__main__":
    main()
