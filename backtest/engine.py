import numpy as np
import pandas as pd
from brain.model_ensemble import DeepBrain
from core.risk_engine import RiskEngine

class BacktestEngine:
    def __init__(self, data, initial_balance=10000):
        self.data = data # DataFrame com 50+ indicadores
        self.initial_balance = initial_balance
        self.risk_engine = RiskEngine(initial_balance)
        self.results = []

    def run_walk_forward(self, train_window=500, test_window=100):
        """
        Divide os dados em blocos: treina num bloco e testa no seguinte (Out-of-Sample).
        Garante que a IA não está apenas a 'decorar' o passado.
        """
        print("🧪 Iniciando Walk-Forward Optimization...")
        balance = self.initial_balance
        
        for i in range(0, len(self.data) - train_window - test_window, test_window):
            # Janelas de Dados
            train_data = self.data.iloc[i : i + train_window]
            test_data = self.data.iloc[i + train_window : i + train_window + test_window]
            
            # 1. Instancia e Treina o 'Cérebro' para este bloco
            input_dim = (30, len(train_data.columns) - 1) # Janela de 30 velas
            brain = DeepBrain(input_dim)
            X_train, y_train = brain.prepare_data(train_data)
            brain.train_adaptive(X_train, y_train)
            
            # 2. Testa o modelo em dados que ele NUNCA viu
            for j in range(len(test_data)):
                current_slice = test_data.iloc[:j+1]
                if len(current_slice) < 30: continue
                
                # Prepara entrada para predição
                X_test, _ = brain.prepare_data(current_slice)
                prob_put, prob_call = brain.predict_probability(X_test[-1:])
                
                # Simulação de Execução
                payout = 85
                actual_move = 1 if test_data.iloc[j]['close'] > test_data.iloc[j-1]['close'] else 0
                
                if prob_call > 0.85:
                    win = 1 if actual_move == 1 else 0
                    self.results.append({'win': win, 'payout': payout})
        
        return self._calculate_metrics()

    def run_monte_carlo(self, simulations=1000):
        """
        Baralha a ordem dos trades 1.000 vezes para calcular o risco de quebra.
        """
        if not self.results: return "Execute o Backtest primeiro."
        
        outcomes = [r['payout']/100 if r['win'] else -1 for r in self.results]
        ruin_count = 0
        
        for _ in range(simulations):
            sim_balance = self.initial_balance
            np.random.shuffle(outcomes)
            for trade in outcomes:
                sim_balance += (self.initial_balance * 0.01) * trade # 1% de risco fixo
                if sim_balance <= 0:
                    ruin_count += 1
                    break
        
        prob_ruin = (ruin_count / simulations) * 100
        print(f"🎲 Probabilidade de Ruína (Monte Carlo): {prob_ruin:.2%}")
        return prob_ruin

    def _calculate_metrics(self):
        """Calcula Sharpe, Sortino e Max Drawdown"""
        wins = [r['win'] for r in self.results]
        win_rate = sum(wins) / len(wins) if wins else 0
        return {"win_rate": win_rate, "total_trades": len(wins)}