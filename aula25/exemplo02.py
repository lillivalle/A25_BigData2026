# pip install fastparquet
#import pandas as pd 
import polars as pl
from datetime import datetime 

ENDERECO_DADOS = './../Dados/'

try:
    start =  datetime.now()

    # LENDO PARQUET Leitura Direta

    #Pandas 0:00:26.256059
    #df_bolsa_familia = pd.read_parquet(ENDERECO_DADOS + 'bolsa_familia.parquet')
    
    #Polars 0:00:07.813037
    df_bolsa_familia = pl.read_parquet(ENDERECO_DADOS + 'bolsa_familia.parquet')
    
    print(df_bolsa_familia.head())
    end = datetime.now()
    print(f'Runtime {end - start}')

except Exception as e:
    print(f'Erro ao ler parquet {e}.')
    