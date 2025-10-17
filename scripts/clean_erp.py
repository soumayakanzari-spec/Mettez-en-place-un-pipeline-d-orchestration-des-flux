import pandas as pd


#this the file used in kestra
def main():
    # Read the input CSV
    df = pd.read_csv('erp.csv', sep=';', encoding='utf-8')
    
    # Clean the data
    df = df.drop_duplicates()
    
    # Save cleaned data
    df.to_csv('erp_clean.csv', index=False)
    df.to_parquet('erp_clean.parquet')

if __name__ == "__main__":
    main()