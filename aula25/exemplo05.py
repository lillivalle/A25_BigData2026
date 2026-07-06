# pip install fastparquet
import polars as pl
from datetime import datetime 

ENDERECO_DADOS = './../Dados/'

try:
    start =  datetime.now()

   # Uso do Categorical para melhorar a performance da RAM
    # StringCache() está desatualizado
    # Uso de Categorical para comparar os municípios repetidos
    df_scan = (
        pl.scan_parquet(ENDERECO_DADOS + 'bolsa_familia.parquet').select(['NOME MUNICÍPIO','VALOR PARCELA']).with_columns([
            pl.col('NOME MUNICÍPIO').cast(pl.Categorical)
        ])
        .group_by('NOME MUNICÍPIO')
        .agg(pl.col('VALOR PARCELA').sum())
        .sort('VALOR PARCELA', descending=True)
    )

    #print(df_scan)
    df_bolsa_familia = df_scan.collect()
    print(df_bolsa_familia.head())

    end = datetime.now()
    print(f'Runtime {end - start}')

except Exception as e:
    print(f'Erro ao ler parquet {e}.')
    
