import telebot
import os
list = os.listdir("images")

token = ""
bot = telebot.TeleBot(token)

@bot.message_handler(commands=['start', 'hello'])
def start(message):
    bot.reply_to(message, "" \
    "Hello! I am {bot.get_me().first_name}!")

@bot.message_handler(commands=['data'])
def send_photo(message):
    for dir in list:
        with open(f'images\{dir}', 'rb') as photo:
            bot.send_photo(message.chat.id, photo)
            bot.reply_to(message, "This image is from the folder: images")

bot.polling()

