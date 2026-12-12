import telebot
from deep_translator import GoogleTranslator

API_TOKEN = 'token'

bot = telebot.TeleBot(API_TOKEN)



@bot.message_handler(commands=['help', 'start'])
def send_welcome(message):
    bot.reply_to(message, """ Hi there I am a translator bot and I am glad to help you

""")



@bot.message_handler(func=lambda message: True)
def translate_message(message):
    try:
         translated = GoogleTranslator(source='auto', target='en').translate(message.text)
         bot.reply_to(message, translated)
    except:
           bot.reply_to(message,"we have a problem with translating the message")



bot.infinity_polling()