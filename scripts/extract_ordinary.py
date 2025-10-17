import pandas as pd

def main():
    # Lecture du fichier CSV
    df = pd.read_csv('/app/data/ca_segment.csv')
    
    # Filtrer les vins ordinaires
    ordinary = df[df['segment'] == 'ordinaire']
    
    # Sauvegarder le résultat
    ordinary.to_csv('/app/output/vins_ordinaire.csv', index=False)

if __name__ == "__main__":
    main()

