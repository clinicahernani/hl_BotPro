import json
import os
import time
import json
import os
class RecoverySystem:
    def __init__(self, filepath="utils/recovery_state.json"):
        self.filepath = filepath

    def save_state(self, balance, loss_streak, active_pairs):
        """Exporta dados críticos para recuperação pós-crash"""
        state = {
            "timestamp": str(time.time()),
            "balance": balance,
            "loss_streak": loss_streak,
            "active_pairs": active_pairs
        }
        try:
            with open(self.filepath, 'w') as f:
                json.dump(state, f)
        except Exception as e:
            print(f"⚠️ Falha ao salvar backup: {e}")

    def load_last_state(self):
        """Tenta recuperar o último estado salvo"""
        if os.path.exists(self.filepath):
            try:
                with open(self.filepath, 'r') as f:
                    return json.load(f)
            except:
                return None
        return None

    def auto_repair_connection(self, api_instance):
        """Tenta restabelecer a conexão em caso de queda"""
        if not api_instance.check_connect():
            print("🔧 Detectada queda de conexão. Tentando auto-reparação...")
            status, reason = api_instance.connect()
            return status
        return True