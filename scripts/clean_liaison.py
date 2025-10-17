import pandas as pd

def main():

    df = pd.read_csv('liaison.csv', sep=';', encoding='utf-8')
    df = df.drop_duplicates()
    df.to_csv('liaison_clean.csv', index=False)



      # Sauvegarder les résultats
    df.to_parquet('liaison_clean.parquet')

if __name__ == "__main__":
    main()