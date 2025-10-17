import pandas as pd
import duckdb

def main():
    # Charger les données nettoyées
    erp = pd.read_csv('/app/data/erp_clean.csv')
    liaison = pd.read_csv('/app/data/liaison_clean.csv')
    web = pd.read_csv('/app/data/web_clean.csv')  
    
    # Connexion DuckDB
    conn = duckdb.connect(database=':memory:')
    
    # Créer les tables virtuelles
    conn.register('erp', erp)
    conn.register('liaison', liaison)
    conn.register('web', web)
    
    # Exécuter la requête de calcul du CA
    query = """
    SELECT 
        e.id,
        e.price,
        w.total_sales AS quantite_vendue,
        (e.price * w.total_sales) AS ca_produit
    FROM erp e
    JOIN liaison l ON e.product_id = l.product_id
    JOIN web w ON l.id_web = w.sku
    """
    ca_df = conn.execute(query).fetchdf()
    
    # Sauvegarder
    ca_df.to_csv('/app/output/ca.csv', index=False)
    print("Fichier CA généré avec succès")

if __name__ == "__main__":
    main()