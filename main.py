import telebot
import os
from dotenv import load_dotenv

load_dotenv()  # Загружает .env файл
# Создаем экземпляр бота
bot = telebot.TeleBot(os.getenv('8465092275:AAHF62HLlSj1mF7jM5dI3Nv0RfqM1h9jYhg'))
# Функция, обрабатывающая команду /start
@bot.message_handler(commands=["start"])
def start(m, res=False):
    bot.send_message(m.chat.id, 'Я на связи. Напиши мне что-нибудь )')
# Получение сообщений от юзера
@bot.message_handler(content_types=["text"])
def handle_text(message):
    bot.send_message(message.chat.id, 'Вы написали: ' + message.text)
# Запускаем бота
bot.polling(none_stop=True, interval=0)