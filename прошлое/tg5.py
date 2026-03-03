import telebot
from currency_converter import CurrencyConverter as CC 
from telebot import types

bot = telebot.TeleBot('8593165728:AAGJySdqTRtknIM6TL_Q3Aj9bl8KayoG8o4')
currency = CC()
amount = 0


@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, 'введите сумму')
    bot.register_next_step_handler(message, summa)
    
    
def summa(message):
    global amount
    try:
        amount = int(message.text.strip())
    except ValueError:
        bot.send_message(message.chat.id, 'неверный формат. впишите сумму')
        bot.register_next_step_handler(message, summa)
        return

    if amount > 0:
        markup = types.InlineKeyboardMarkup(row_width=2) #row_width сколько кнопок в ряду
        btn1 = types.InlineKeyboardButton('USD/EUR', callback_data='usd/eur')
        btn2 = types.InlineKeyboardButton('EUR/USD', callback_data='eur/usd')
        btn3 = types.InlineKeyboardButton('USD/GBP', callback_data='usd/gbp')
        btn4 = types.InlineKeyboardButton('другое значение', callback_data='else')
        markup.add(btn1, btn2, btn3, btn4)
        bot.send_message(message.chat.id, 'выберите пару валют', reply_markup=markup)
    else:
        bot.send_message(message.chat.id, 'число меньше или равно 0, впишите сумму')
        bot.register_next_step_handler(message, summa)
        return
    
@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    if call.data != 'else':
        values = call.data.upper().split('/') #upper приводит значение к верхнему регистру, split позволяет разделить строку по символам
        res = currency.convert(amount, values[0], values[1]) #принимает значение числа и пару валют
        bot.send_message(call.message.chat.id, f'получается: {round(res, 2)}. можете заново вписать сумму') #round округляет число, а цифра возле res показывает сколько будет цифр после запятой
        bot.register_next_step_handler(call.message, summa)
    else:
        bot.send_message(call.message.chat.id, 'введите пару значений через слеш')
        bot.register_next_step_handler(call.message, my_currency)
        

def my_currency(message):
    try:
        values = message.text.upper().split('/')
        res = currency.convert(amount, values[0], values[1])
        bot.send_message(message.chat.id, f'получается: {round(res, 2)}. можете заново вписать сумму')
        bot.register_next_step_handler(message, summa)
    except Exception:
        bot.send_message(message.chat.id, 'попробуйте ввести названия валют через слеш, например usd/eur')
        bot.register_next_step_handler(message, my_currency)
        

bot.polling(none_stop=True)