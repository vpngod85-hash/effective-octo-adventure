import os
import telebot

TOKEN = os.environ["BOT_TOKEN"]
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(message, "👑 به مدیریت تهران VIP خوش آمدید!")

@bot.message_handler(content_types=["new_chat_members"])
def welcome(message):
    for member in message.new_chat_members:
        bot.send_message(
            message.chat.id,
            f"💜 خوش آمدی {member.first_name}!\nبه گروه MITING TEHRAN VIP TREND خوش آمدی 👑"
        )

@bot.message_handler(commands=["rules"])
def rules(message):
    bot.reply_to(message, "📌 احترام، رعایت حریم خصوصی و ممنوعیت تبلیغات بدون اجازه الزامی است.")

@bot.message_handler(commands=["help"])
def help_command(message):
    bot.reply_to(message, "/start\n/rules\n/help")

bot.infinity_polling()
