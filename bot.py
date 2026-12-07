
import os
import threading
import telebot
from flask import Flask

TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("BOT_TOKEN is missing")

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@app.route("/")
def home():
    return "MITING TEHRAN VIP TREND - Bot is running!"

@app.route("/health")
def health():
    return "OK", 200

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(
        message,
        "👑 خوش آمدید به گروه MITING TEHRAN VIP TREND"
    )

@bot.message_handler(commands=["rules"])
def rules(message):
    bot.reply_to(
        message,
        "📌 احترام، رعایت حریم خصوصی و ممنوعیت تبلیغات بدون اجازه الزامی است."
    )

@bot.message_handler(commands=["help"])
def help_command(message):
    bot.reply_to(message, "راهنمای ربات آماده است.")

def run_bot():
    bot.infinity_polling(skip_pending=True)

if __name__ == "__main__":
    threading.Thread(target=run_bot, daemon=True).start()
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
