import telebot 
import webbrowser


bot = telebot.TeleBot('8593165728:AAGJySdqTRtknIM6TL_Q3Aj9bl8KayoG8o4')

@bot.message_handler(commands=['site', 'website'])
def site(message):
    webbrowser.open('https://itproger.com')


@bot.message_handler(commands=['start', 'main', 'hello'])
def main(message):
    bot.send_message(message.chat.id, f'привет, {message.from_user.first_name} {message.from_user.last_name}') #с помощью message можно обращаться к разным командам из всей библиотеки message
    
@bot.message_handler(commands=['help'])
def main(messege):
    bot.send_message(messege.chat.id, '<b>help</b> <em><u>information</u></em>', parse_mode='html') #pars_mode позволяет форматировать текст

@bot.message_handler() #если ничего не вписывать в декоратор то он будет работать с сообщениями от самого пользователя
def info(message):
    if message.text.lower() == 'привет':
         bot.send_message(message.chat.id, f'привет, {message.from_user.first_name} {message.from_user.last_name}')
    elif message.text.lower() == 'id':
        bot.reply_to(message, f'ID: {message.from_user.id}') #reply_to ответ на предыдущее сообщение


bot.polling(non_stop=True) #заставляет постоянно выполняться программу