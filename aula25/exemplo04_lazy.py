# pip install fastparquet
import polars as pl
from datetime import datetime 

ENDERECO_DADOS = './../Dados/'

try:
    start =  datetime.now()

    # LENDO PARQUET - Leitura Preguiçosa (LazzyFrame) - SCAN_PARQUET 

    # Métodos que geram o plano de execução (.lazy() e .scan_parquet())

    #lazy_bolsa_familia = pl.read_parquet(ENDERECO_DADOS + 'bolsa_familia.parquet').lazy() # 0:00:19.633864
    
    lazy_bolsa_familia = pl.scan_parquet(ENDERECO_DADOS + 'bolsa_familia.parquet').lazy() # 0:00:03.349823
    #print(lazy_bolsa_familia) # Imprimindo plano de execução

    lazy_bolsa_familia = lazy_bolsa_familia.select([
        'NOME MUNICÍPIO','VALOR PARCELA'
    ])
 
    lazy_bolsa_familia = lazy_bolsa_familia.group_by(
        'NOME MUNICÍPIO'
    ).agg(
        pl.col('VALOR PARCELA').sum()
    )
    # '.agg' método de agregação pega o qualitativa e agrega
    lazy_bolsa_familia = lazy_bolsa_familia.sort(by='VALOR PARCELA', descending=True)

    df_bolsa_familia = lazy_bolsa_familia.collect() #carrega os dados

    print(df_bolsa_familia)

    end = datetime.now()
    print(f'Runtime {end - start}')

except Exception as e:
    print(f'Erro ao ler parquet {e}.')
    
