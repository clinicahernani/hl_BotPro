# brain/model.py
import pandas as pd

class NeuralNetwork:
    def __init__(self):
        # Aqui futuramente carregaremos o seu modelo .h5 ou .pkl
        self.threshold = 0.85 # Nível de certeza mínima

    def predict(self, df):
        """
        Recebe o DataFrame com 50+ indicadores e decide a entrada.
        Retorna: Direção (CALL/PUT) e Confiança (0.0 a 1.0)
        """
        if df is None or len(df) < 2:
            return "WAIT", 0.0

        # Pega a última vela processada com indicadores
        ultima = df.iloc[-1]
        
        # EXEMPLO DE LÓGICA NEURONAL (Substitua pela sua arquitetura real)
        # Aqui a IA verifica confluências de múltiplos indicadores
        score_call = 0
        score_put = 0

        # Exemplo: RSI sobrevendido + Preço acima da média (Confluência)
        if 'rsi' in ultima and ultima['rsi'] < 30: score_call += 0.4
        if 'ema_20' in ultima and ultima['close'] > ultima['ema_20']: score_call += 0.5
        
        if 'rsi' in ultima and ultima['rsi'] > 70: score_put += 0.4
        if 'ema_20' in ultima and ultima['close'] < ultima['ema_20']: score_put += 0.5

        if score_call > self.threshold:
            return "CALL", score_call
        elif score_put > self.threshold:
            return "PUT", score_put
            
        return "WAIT", 0.0