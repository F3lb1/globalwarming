import telebot

# Замени 'TOKEN' на токен твоего бота
bot = telebot.TeleBot("7950629445:AAGmOcdy11KmW4Ch6Ger3_EDNl47LcApZgI")

@bot.message_handler(commands=['start','help'])
def send_welcome(message):
    bot.reply_to(message, """Привет! Я твой Telegram бот.
Я меня есть такие команды как: 
/dailyinfo ()
/news""")
    


# Запускаем бота
bot.polling()