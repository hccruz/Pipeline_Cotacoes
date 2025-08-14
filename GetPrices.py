import os
import time
import pandas as pd
from GetCommodities import get_commodities_df
from GetBitcoin import get_bitcoin_df

SLEEP_TIME = 60  # Tempo de espera em segundos
CVS_FILE = 'cotacoes.csv'

if __name__ == "__main__":
    # Se quiser garantir cabeçalho na primeira execução, crie o arquivo vazio com header:
    if not os.path.exists(CVS_FILE):
        # escreve cabeçalho apenas uma vez
        cols = ['ativo', 'preco', 'moeda', 'horario_coleta']
        pd.DataFrame(columns=cols).to_csv(CVS_FILE, index=False)
    
    while True:
        # Coleta
        df_btc = get_bitcoin_df()
        df_comm = get_commodities_df()
        
        # Juntar os DataFrames
        df_precos = pd.concat([df_btc, df_comm], ignore_index=True)
        
        # Salvar no CSV (sem cabeçalho)
        df_precos.to_csv(CVS_FILE, mode='a', header=False, index=False)
        
        # Imprimer o DataFrame final
        print(df_precos)
        print('✅ Cotações obtidas com sucesso!')
        
        # Esperar 1 segundo antes de finalizar
        time.sleep(SLEEP_TIME)