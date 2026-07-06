# pip install fastparquet
import polars as pl
from datetime import datetime 

ENDERECO_DADOS = './../Dados/'

try:
    start =  datetime.now()

    # LENDO PARQUET - Leitura Preguiçosa (LazzyFrame) - SCAN_PARQUET 

    #Polars 0:00:11.129826
    # scan_parquet gera um plano de execução. Não traz os dados para a memória
    df_scan = pl.scan_parquet(ENDERECO_DADOS + 'bolsa_familia.parquet') #troca o método pra Scan
    # print(df_scan) # printa o plano de execução

    #Pré processamento ...

    df_bolsa_familia = df_scan.collect() # quando usa o scan_parquet tem que usar o collect
    print(df_bolsa_familia.head(5))
 
    end = datetime.now()
    print(f'Runtime {end - start}')

except Exception as e:
    print(f'Erro ao ler parquet {e}.')
    
