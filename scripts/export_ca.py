import pandas as pd

def main():
    # Lire le fichier CSV
    df = pd.read_csv('/app/data/ca_segment.csv')
    
    # Exporter au format Excel
    df.to_excel('/app/output/rapport_chiffre_affaires.xls', index=False)

if __name__ == "__main__":
    main()

