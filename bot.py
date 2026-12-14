import os
from dotenv import load_dotenv
import telebot

load_dotenv()
BOT_TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Salut! Je suis un bot créé par Moustapha (https://behmoustapha.github.io/) ! \n\n Mes fonctionnalités: \n\n /hello - dire bonjour  \n\n")

@bot.message_handler(commands=['hello'])
def send_welcome(message):
    bot.reply_to(message, "Salut! Comment ça va ?")


@bot.message_handler(func=lambda msg: True)
def echo_all(message):
    bot.reply_to(message, message.text)

bot.infinity_polling()