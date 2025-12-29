# config/assets.py

# Dicionário de ativos disponíveis na Deriv
AVAILABLE_ASSETS = {
    "1": {"name": "Volatility 10 Index", "symbol": "R_10"},
    "2": {"name": "Volatility 75 Index", "symbol": "R_75"},
    "3": {"name": "Volatility 100 Index", "symbol": "R_100"},
    "4": {"name": "EUR/USD (Forex)", "symbol": "frxEURUSD"},
    "5": {"name": "GBP/USD (Forex)", "symbol": "frxGBPUSD"},
    "6": {"name": "BTC/USD (Crypto)", "symbol": "cryBTCUSD"}
}

def get_asset_by_choice(choice):
    return AVAILABLE_ASSETS.get(choice, AVAILABLE_ASSETS["2"]) # Padrão V75