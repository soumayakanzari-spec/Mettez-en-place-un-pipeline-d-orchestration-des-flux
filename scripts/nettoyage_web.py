import pandas as pd

def main():
    # Charger les données
    df = pd.read_csv('web.csv', sep=';', encoding='utf-8')


# Charger le CSV
df = pd.read_csv("web.csv")

# Garder uniquement les lignes où la première colonne commence par un chiffre
# On suppose ici que la première colonne s'appelle 'sku' (tu peux adapter)
df = df[df['sku'].astype(str).str.match(r'^\d')]

# Sauvegarder le fichier nettoyé
df.to_csv("csv_nettoye.csv", index=False)
