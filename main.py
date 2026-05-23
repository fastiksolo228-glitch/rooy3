from flask import Flask
from threading import Thread
from telebot import TeleBot
import os

app = Flask(name)
bot = TeleBot(os.environ.get("BOT_TOKEN"))

@app.route('/')
def home():
    return "Bot is alive!"

def run():
    app.run(host='0.0.0.0', port=10000)

@bot.message_handler(commands=["start"])
def start(salom):
    bot.reply_to(salom, "Assalomu alaykum uzlashlik yaxshi ish em...")

@bot.message_handler(commands=["qizlar"])
def qizlar(salom):
    bot.reply_to(salom, "Qizlar 5 dona")

@bot.message_handler(commands=["bollar"])
def bollar(salom):
    bot.reply_to(salom, "Bollar 7 dona")

Thread(target=run).start()
bot.infinity_polling()