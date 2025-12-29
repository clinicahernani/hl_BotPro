import numpy as np

class RegimeDetector:
    def __init__(self):
        self.last_regime = "UNKNOWN"

    def identify_regime(self, df):
        """
        Classifica o estado do mercado para ajustar o Position Sizing.
        """
        try:
            # Analisa a última linha de dados processados
            last_row = df.iloc[-1]
            
            adx = last_row['ADX_14']    # Força da tendência
            dmp = last_row['DMP_14']    # Pressão de compra
            dmn = last_row['DMN_14']    # Pressão de venda
            atr = last_row['ATR_14']    # Volatilidade (ATR)
            
            # Lógica de Classificação de Regime
            if adx > 25:
                if dmp > dmn:
                    regime = "BULL_TREND"  # Tendência de Alta
                else:
                    regime = "BEAR_TREND"  # Tendência de Baixa
            elif adx < 20:
                regime = "RANGING"        # Mercado Lateral (Perigoso)
            else:
                regime = "TRANSITION"     # Mudança de fase
            
            self.last_regime = regime
            
            # Retorna o regime e a volatilidade para o Risk Engine
            return regime, atr

        except Exception as e:
            return "UNKNOWN", 0
