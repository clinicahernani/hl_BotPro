# config/universe.py

# Pares principais para monitoramento simultâneo
PARES_ATIVOS = [
    "EURUSD", "GBPUSD", "USDJPY", 
    "AUDUSD", "EURJPY", "BTCUSD", "ETHUSD"
]

# Matriz de Correlação Inicial (Será atualizada dinamicamente)
# Evita abrir CALL em dois pares que se movem exatamente iguais
CORRELATION_LIMIT = 0.85