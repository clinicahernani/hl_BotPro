import time
import pandas as pd
import json
from data.indicators import TechnicalIndicators
from data.calendar import NewsGuard

class DataCollector:
    def __init__(self, api_instance):
        self.api = api_instance
        self.indicators = TechnicalIndicators()
        self.news_guard = NewsGuard()

    def get_market_data(self, asset, timeframe=60, count=1000):
        # 1. News Guard (Ignora se for índice sintético)
        if not (asset.startswith('R_') or asset.startswith('10')):
            is_safe = self.news_guard.is_safe_to_trade(asset)
            if not is_safe:
                return None, "BLOQUEIO_NOTICIA"

        # 2. Coleta de Velas via WebSocket Deriv
        try:
            request = {
                "ticks_history": asset,
                "adjust_start_time": 1,
                "count": count,
                "end": "latest",
                "style": "candles",
                "granularity": timeframe
            }
            self.api.ws.send(json.dumps(request))
            response = json.loads(self.api.ws.recv())
            
            if "error" in response:
                return None, response['error']['message']
            
            df = pd.DataFrame(response.get("candles", []))
            
            # 3. Processamento de Indicadores
            full_df = self.indicators.get_all_indicators(df)
            return full_df, "SUCCESS"
        except Exception as e:
            return None, str(e)