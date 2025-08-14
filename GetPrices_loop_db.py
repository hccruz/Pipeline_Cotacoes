import os
import time
import pandas as pd
from GetCommodities import get_commodities_df
from GetBitcoin import get_bitcoin_df
from sqlalchemy import create_engine
from datetime import datetime
from dotenv import load_dotenv
from pathlib import Path

# =========================
# 1️⃣ CARREGAR VARIÁVEIS DE AMBIENTE
# =========================
load_dotenv(Path(__file__).parent / '.env_cotacoes', override=True)

DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")
if not DB_USER or not DB_PASS:
    raise ValueError("⚠️ Variáveis de ambiente DB_USER e DB_PASS não estão definidas.")


# =========================
# 2️⃣ CONFIGURAÇÃO DA CONEXÃO COM MYSQL
# =========================
DATABASE_URL = f"mysql+pymysql://{DB_USER}:{DB_PASS}@localhost:3306/db_cotacoes"
engine = create_engine(DATABASE_URL, echo=True)  # echo=True mostra os comandos SQL no console

SLEEP_TIME = 60  # Tempo de espera em segundos

# =========================
# 3️⃣ LOOP DE COLETA E INSERÇÃO
# =========================
if __name__ == "__main__":
    while True:
        # Coleta
        df_btc = get_bitcoin_df()
        df_comm = get_commodities_df()
        
        # Garantir que a coluna 'horario_coleta' seja datetime
        df_btc["horario_coleta"] = pd.to_datetime(df_btc["horario_coleta"])
        df_comm["horario_coleta"] = pd.to_datetime(df_comm["horario_coleta"])
        
        # Juntar os DataFrames
        df_precos = pd.concat([df_btc, df_comm], ignore_index=True)
        
        # Inserir no banco(append)
        df_precos.to_sql('cotacao', engine, if_exists='append', index=False)
        
        # Imprimir o DataFrame final
        print(df_precos)
        print('✅ Cotações obtidas com sucesso!')
        
        # Esperar 60 segundos antes de finalizar
        time.sleep(SLEEP_TIME)