import requests
import time
import threading
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# === CONFIG ===
TOKEN = "8740569895:AAHXioYkKxXltlqdPblNWYWp6N6Wtm_Kk0M"

# Store alerts in memory (later replace with DB)
alerts = []

# === COMMANDS ===

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Send alerts like:\n/alert bitcoin 70000 above\n/alert ethereum 3000 below"
    )

async def alert(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        user_id = update.effective_chat.id
        coin = context.args[0].lower()
        price = float(context.args[1])
        condition = context.args[2].lower()

        alerts.append({
            "user_id": user_id,
            "coin": coin,
            "price": price,
            "condition": condition
        })

        await update.message.reply_text(
            f"Alert set: {coin} {condition} {price}"
        )

    except:
        await update.message.reply_text("Usage: /alert bitcoin 70000 above")

async def list_alerts(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_chat.id
    user_alerts = [a for a in alerts if a["user_id"] == user_id]

    if not user_alerts:
        await update.message.reply_text("No alerts set.")
        return

    msg = ""
    for a in user_alerts:
        msg += f"{a['coin']} {a['condition']} {a['price']}\n"

    await update.message.reply_text(msg)

# === PRICE CHECKER ===

def get_prices(coins):
    url = "https://api.coingecko.com/api/v3/simple/price"
    params = {
        "ids": ",".join(coins),
        "vs_currencies": "usd"
    }
    response = requests.get(url, params=params)
    return response.json()

def check_alerts(app):
    while True:
        if alerts:
            coins = list(set([a["coin"] for a in alerts]))
            prices = get_prices(coins)

            for alert in alerts[:]:
                coin = alert["coin"]
                current_price = prices[coin]["usd"]

                if alert["condition"] == "above" and current_price >= alert["price"]:
                    app.bot.send_message(
                        chat_id=alert["user_id"],
                        text=f"{coin.upper()} is above ${alert['price']} (Now: ${current_price})"
                    )
                    alerts.remove(alert)

                elif alert["condition"] == "below" and current_price <= alert["price"]:
                    app.bot.send_message(
                        chat_id=alert["user_id"],
                        text=f"{coin.upper()} is below ${alert['price']} (Now: ${current_price})"
                    )
                    alerts.remove(alert)

        time.sleep(30)

# === MAIN ===

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("alert", alert))
app.add_handler(CommandHandler("list", list_alerts))

# Run checker in background
threading.Thread(target=check_alerts, args=(app,), daemon=True).start()

app.run_polling()