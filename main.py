from utils.messenger import send_telegram_msg
import os
import time
from config.settings import DERIV_API_TOKEN, ASSETS_TO_SCAN, VALOR_ENTRADA
from iqoptionapi.api import DerivAPI
from data.collector import DataCollector
from utils.messenger import send_telegram_msg
from brain.model import NeuralNetwork # Agora importamos do lugar certo

def main():
    os.system('clear')
    print("====================================================")
    print("🧠 HL QUANT PRO - MODO PREDADOR ATIVADO")
    print("====================================================")

    api = DerivAPI(DERIV_API_TOKEN)
    status, reason = api.connect()

    if not status:
        print(f"❌ Falha: {reason}")
        return

    # Inicializa os componentes
    ia = NeuralNetwork()
    collector = DataCollector(api)
    
    print(f"✅ Conectado! Saldo: ${api.account_info.get('balance')} | IA Ativa.")
    send_telegram_msg("🚀 *HL QUANT PRO ONLINE* - Modo Predador Ativado")

    while True:
        for symbol in ASSETS_TO_SCAN:
            print(f"🔍 Scanner IA: Analisando {symbol}...", end="\r")
            
            df, msg = collector.get_market_data(symbol)
            
            if msg == "SUCCESS":
                # A IA toma a decisão independente baseada no DF
                direcao, confianca = ia.predict(df)
                
                if direcao != "WAIT":
                    msg_trade = f"🔥 *OPORTUNIDADE EM {symbol}*\n🎯 Sinal: `{direcao}`\n🧠 Confiança: `{confianca*100:.1f}%`"
                    print(f"\n{msg_trade}")
                    send_telegram_msg(msg_trade)
                    
                    # Executa na Deriv
                    api.buy(VALOR_ENTRADA, symbol, direcao)
        
            time.sleep(1.5) # Evita sobrecarga e respeita limites da API

if __name__ == "__main__":
    main()