import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import RobustScaler

class DeepBrain:
    def __init__(self):
        # Usamos uma floresta de decisão: robusta e rápida para trading
        self.model = RandomForestClassifier(n_estimators=100, max_depth=10, random_state=42)
        self.scaler = RobustScaler()
        self.is_trained = False

    def train_initial(self, df):
        """Treina a IA com os dados históricos iniciais"""
        try:
            data = df.select_dtypes(include=[np.number]).dropna()
            # Target: 1 se o preço subiu na próxima vela, 0 se desceu
            y = (data['close'].shift(-1) > data['close']).astype(int)[:-1]
            X = data[:-1]
            
            X_scaled = self.scaler.fit_transform(X)
            self.model.fit(X_scaled, y)
            self.is_trained = True
            return True
        except:
            return False

    def predict_signal(self, df):
        """Gera probabilidade de CALL e PUT"""
        if not self.is_trained:
            # Treina rapidamente se ainda não tiver sido treinado
            self.train_initial(df)
            
        try:
            current_data = df.tail(1).select_dtypes(include=[np.number])
            X_scaled = self.scaler.transform(current_data)
            
            # Pega as probabilidades da floresta de decisão
            probs = self.model.predict_proba(X_scaled)[0]
            prob_put = probs[0]
            prob_call = probs[1]
            
            return prob_call, prob_put
        except:
            return 0.5, 0.5
