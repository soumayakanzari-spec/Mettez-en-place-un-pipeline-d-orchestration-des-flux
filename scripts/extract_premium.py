import pandas as pd

def main():
    # Lecture du fichier CSV
    df = pd.read_csv('/app/data/ca_segment.csv')
    
    # Filtrer les vins premium
    premium = df[df['segment'] == 'premium']
    
    # Sauvegarder le résultat
    premium.to_csv('/app/output/vins_premium.csv', index=False)

if __name__ == "__main__":
    main()
