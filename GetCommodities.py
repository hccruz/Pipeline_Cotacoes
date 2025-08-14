import yfinance as yf
import pandas as pd
from datetime import datetime

def get_commodities_df() -> pd.DataFrame:
    """
    Fetches the latest commodity prices and returns them in a pandas DataFrame.
    
    Returns:
        pd.DataFrame: A DataFrame containing commodity names, their latest prices, and the date of the price.
    """
    # List of commodity tickers on Yahoo Finance
    commodities = [
        'GC=F',
        'SI=F',
        'CL=F',
    ]
    
    dfs = []
    
    for comm in commodities:
        # Última cotação (1 minuto)
        ultimo_df = yf.Ticker(comm).history(period="1d", interval="1m")[['Close']].tail(1)
        
        # Renomear colunas e adicionar informações adicionais
        ultimo_df = ultimo_df.rename(columns={'Close': 'preco'})
        ultimo_df['ativo'] = comm
        ultimo_df['moeda'] = 'USD'
        ultimo_df['horario_coleta'] = datetime.now()
        
        # Garantir ordem das colunas
        ultimo_df = ultimo_df[['ativo', 'preco', 'moeda', 'horario_coleta']]
        
        dfs.append(ultimo_df)
    
    # Concatenar todos os dataframes
    return pd.concat(dfs, ignore_index=True)

if __name__ == "__main__":
    df = get_commodities_df()
    print(df)# -*- coding: utf-8 -*-
    print('✅ Cotação do Commodities obtida com sucesso!')