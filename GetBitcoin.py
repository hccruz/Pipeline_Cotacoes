import requests
import pandas as pd
from datetime import datetime

def get_bitcoin_df() -> pd.DataFrame:
    # URL para obter o preço do Bitcoin
    url = 'https://api.coinbase.com/v2/prices/spot'
    resposta = requests.get(url)
    data = resposta.json()

    # Extrair os dados que eu quero
    preco_bitcoin = data['data']['amount']
    ativo = data['data']['base']  # "BTC"
    moeda = data['data']['currency']  # "USD"
    horario_de_coleta = datetime.now()

    # Criado DataFrame no padrão português
    df_bitcoin = pd.DataFrame((
        {
            'ativo': ativo,
            'preco': preco_bitcoin,
            'moeda': moeda,
            'horario_coleta': horario_de_coleta
        },
    ), index=[0])
    
    return df_bitcoin

if __name__ == '__main__':
    df = get_bitcoin_df()
    print(df)
    print('✅ Cotação do Bitcoin obtida com sucesso')