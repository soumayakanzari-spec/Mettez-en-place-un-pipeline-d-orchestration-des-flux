import pandas as pd

def main():
    # Charger les données
    df = pd.read_csv('web.csv', sep=';', encoding='utf-8')
    
    # Supprimer les doublons exacts
    df = df.drop_duplicates()

    # S'assurer que 'total_sales' est bien numérique
    df['total_sales'] = pd.to_numeric(df['total_sales'], errors='coerce')

    # Supprimer les lignes où 'sku' ou 'total_sales' est manquant
    df = df.dropna(subset=['sku', 'total_sales'])

    # Grouper par SKU et sommer les total_sales
    df = df.groupby('sku', as_index=False)['total_sales'].sum()

    # Sauvegarder les résultats
    df.to_csv('web_clean.csv', index=False)
    df.to_parquet('web_clean.parquet')

if __name__ == "__main__":
    main()
