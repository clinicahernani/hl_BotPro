import requests
from config.settings import TELEGRAM_TOKEN, TELEGRAM_CHAT_ID

class TelegramBot:
    def __init__(self):
        self.token = TELEGRAM_TOKEN
        self.chat_id = TELEGRAM_CHAT_ID
        self.base_url = f"https://api.telegram.org/bot{self.token}/sendMessage"

    def send_msg(self, text):
        """Envia mensagem formatada em Markdown"""
        payload = {
            "chat_id": self.chat_id,
            "text": text,
            "parse_mode": "Markdown"
        }
        try:
            requests.post(self.base_url, data=payload, timeout=10)
        except Exception as e:
            print(f"❌ Falha ao enviar Telegram: {e}")

    def report_trade(self, asset, side, value, result, profit, balance):
        """Envia um card detalhado da operação"""
        emoji = "✅ WIN" if result == "win" else "❌ LOSS"
        msg = (
            f"📊 *TRADE EXECUTADO*\n"
            f"━━━━━━━━━━━━━━━\n"
            f"🔹 *Ativo:* `{asset}`\n"
            f"🔹 *Direção:* `{side.upper()}`\n"
            f"🔹 *Investimento:* `${value:.2f}`\n"
            f"━━━━━━━━━━━━━━━\n"
            f"🎯 *Resultado:* {emoji}\n"
            f"💰 *Lucro/Prejuízo:* `${profit:.2f}`\n"
            f"🏦 *Saldo Atual:* `${balance:.2f}`"
        )
        self.send_msg(msg)

    def report_status(self, stats):
        """Envia resumo da performance diária"""
        msg = (
            f"📈 *RELATÓRIO DE PERFORMANCE*\n"
            f"━━━━━━━━━━━━━━━\n"
            f"✅ Wins: `{stats['wins']}` | ❌ Losses: `{stats['losses']}`\n"
            f"📊 Win Rate: `{stats['win_rate']:.2%}`\n"
            f"💵 Lucro Total: `${stats['total_profit']:.2f}`\n"
            f"🛡️ Drawdown: `{stats['drawdown']:.2%}`"
        )
        self.send_msg(msg)