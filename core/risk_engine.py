from config.settings import VALOR_ENTRADA_BASE, PERCENTUAL_RISCO_MAX

class RiskEngine:
    def __init__(self, initial_balance):
        self.balance = initial_balance

    def calculate_position(self, prob, atr, regime, payout):
        """
        Calcula o lote dinâmico para proteção do capital.
        """
        # 1. Ajuste por Confiança (Kelly Criterion simplificado)
        if prob < 0.60: return 0 # Filtro de confiança mínima
        
        # 2. Ajuste por Volatilidade (ATR)
        # Se a volatilidade subir, o tamanho da posição desce proporcionalmente
        vol_multiplier = 1.0 / (atr + 0.00001)
        
        # 3. Ajuste por Regime de Mercado
        regime_multiplier = 1.0
        if regime == "RANGING":
            regime_multiplier = 0.5 # Corta o risco a metade em mercados laterais
        
        # 4. Cálculo Final
        valor_sugerido = self.balance * (VALOR_ENTRADA_BASE / 100) * prob * vol_multiplier * regime_multiplier
        
        # Garante que não excede o risco máximo por trade
        max_risco = self.balance * PERCENTUAL_RISCO_MAX
        valor_final = min(valor_sugerido, max_risco)
        
        return round(max(valor_final, 2.0), 2) # Mínimo de $2 para IQ Option
