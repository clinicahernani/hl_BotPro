# Configurações de Conexão
DERIV_API_TOKEN = "YPEk3rjCR5qNqbg" # Substitua pelo seu Token real
APP_ID = "118648"
TELEGRAM_TOKEN = "8403727928:AAFJ9FBUGrkPgDLJhE3QWO1AnGDO8GSUp3o"
TELEGRAM_CHAT_ID = "1700020983"

# Lista de Ativos para a Rede Neuronal Varrer (Scanner)
ASSETS_TO_SCAN = [
    "R_10", "R_25", "R_50", "R_75", "R_100", # Índices Sintéticos (24/7)
    "frxEURUSD", "frxGBPUSD", "frxAUDUSD"    # Forex (Apenas dias úteis)
]

# Gerenciamento de Banca
VALOR_ENTRADA = 2.0
STOP_LOSS = 50.0
STOP_WIN = 100.0

# Filtros de Notícias (Apenas para Forex)
NEWS_IMPACT_LIMIT = 2
TIME_WINDOW_NEWS = 30