import requests
from datetime import datetime, timedelta
from config.settings import NEWS_IMPACT_LIMIT, TIME_WINDOW_NEWS

class NewsGuard:
    def __init__(self):
        # Usaremos uma API gratuita de calendário económico (ex: FinancialModelingPrep ou Investing-scrapper)
        self.api_url = "https://nfs.faireconomy.media/ff_calendar_thisweek.json"
        self.cached_events = []
        self.last_update = None

    def update_calendar(self):
        """Atualiza a lista de notícias da semana"""
        try:
            response = requests.get(self.api_url, timeout=10)
            if response.status_code == 200:
                self.cached_events = response.json()
                self.last_update = datetime.now()
                return True
        except Exception as e:
            print(f"⚠️ Erro ao atualizar calendário: {e}")
        return False

    # ... (manter o início do arquivo igual)

    def is_safe_to_trade(self, asset):
        """
        Verifica notícias. Ignora se for Índice Sintético da Deriv.
        """
        # Se for um índice sintético (Ex: R_100, R_75, 10HZ), ignora notícias
        if asset.startswith('R_') or asset.startswith('10'):
            return True

        if not self.cached_events or (datetime.now() - self.last_update).total_seconds() > 3600:
            self.update_calendar()

        # ... (resto da lógica de filtragem de moedas baseada no seu código)
        return True

    def _get_impact_level(self, impact_str):
        """Converte a string de impacto para um valor numérico comparável"""
        mapping = {
            'Low': 1,
            'Medium': 2,
            'High': 3
        }
        return mapping.get(impact_str, 0)