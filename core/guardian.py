import time
from config.settings import MAX_DAILY_DRAWDOWN

class Guardian:
    def __init__(self, api_instance):
        self.api = api_instance
        self.loss_streak = 0
        self.emergency_lock = False

    def anti_martingale_check(self, last_result):
        """
        Bloqueia a progressão se o mercado estiver errático.
        Se houver 3 perdas seguidas, ativa o bloqueio de segurança.
        """
        if last_result == "win":
            self.loss_streak = 0
        else:
            self.loss_streak += 1

        if self.loss_streak >= 3:
            self.emergency_lock = True
            return "CAPITAL_PRESERVATION_MODE"
        return "SAFE"

    def emergency_stop(self, current_balance, initial_balance):
        """Verificação de Drawdown Crítico"""
        drawdown = (initial_balance - current_balance) / initial_balance
        if drawdown >= MAX_DAILY_DRAWDOWN:
            self.emergency_lock = True
            return True
        return False

    def validate_connection(self):
        """Verifica se a latência da API é aceitável para operar"""
        start_time = time.time()
        if self.api.check_connect():
            latency = (time.time() - start_time) * 1000
            return latency < 500 # Se > 500ms, o risco de 'delay' na entrada é alto
        return False