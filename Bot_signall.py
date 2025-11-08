import time
import requests
from telegram import Bot
from telegram.ext import Updater, CommandHandler

# ✅ Të dhënat e tua (mos ndrysho asgjë)
TELEGRAM_BOT_TOKEN = "8315907284:AAHz97AgHjU0053A6r-gx99TGMh6PQuCs08"
CHAT_ID = 8441259926
FINNHUB_API_KEY = "d47m8e1r01qkdqhrc5agd47m8e1r01qkdqhrc5b0"

bot = Bot(token=TELEGRAM_BOT_TOKEN)

CRYPTO = ["BINANCE:BTCUSDT", "BINANCE:ETHUSDT", "BINANCE:BNBUSDT", "BINANCE:SOLUSDT"]
STOCKS = ["AAPL", "META", "AMZN", "MSFT", "TSLA", "NVDA", "GOOGL"]

def get_price(symbol):
    url = f"https://finnhub.io/api/v1/quote?symbol={symbol}&token={FINNHUB_API_KEY}"
    try:
        r = requests.get(url, timeout=10)
        data = r.json()
        return data.get("c", 0)
    except:
        return 0

def get_signal(price):
    # Logjikë e thjeshtë sinjali
    if price <= 0:
        return "❌ No data"
    elif price % 3 == 0:
        return "🟢 BUY"
    elif price % 2 == 0:
        return "🔴 SELL"
    else:
        return "🟡 HOLD"

def send_signals(context):
    message = "📊 *SINALE TREGTARE (30min)*\n\n"

    message += "🪙 *Kriptovaluta*\n"
    for s in CRYPTO:
        price = get_price(s)
        signal = get_signal(price)
        message += f"{s.split(':')[-1]} → ${price:.2f} → {signal}\n"

    message += "\n📈 *Aksione*\n"
    for s in STOCKS:
        price = get_price(s)
        signal = get_signal(price)
        message += f"{s} → ${price:.2f} → {signal}\n"

    bot.send_message(chat_id=CHAT_ID, text=message, parse_mode="Markdown")

def start(update, context):
    update.message.reply_text("✅ Boti aktiv — do dërgojë sinjale çdo 30 minuta!")
    context.job_queue.run_repeating(send_signals, interval=1800, first=5)

updater = Updater(TELEGRAM_BOT_TOKEN)
dp = updater.dispatcher
dp.add_handler(CommandHandler("start", start))

print("🤖 Boti po punon në server...")
updater.start_polling()
updater.idle()
