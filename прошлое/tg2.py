import telebot 
from telebot import types

bot = telebot.TeleBot('8593165728:AAGJySdqTRtknIM6TL_Q3Aj9bl8KayoG8o4')

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup() 
    btn1 = types.KeyboardButton('перейти на сайт') 
    btn2 = types.KeyboardButton('удалить фото')
    btn3 = types.KeyboardButton('изменить текст')
    markup.row(btn1)
    markup.row(btn2, btn3)
    file = open('./photo.png', 'rb') #обращение к файлу
    #bot.send_photo(message.chat.id, file, reply_markup=markup) #вывод какого либо файла
    #bot.send_message(message.chat.id, 'привет', reply_markup=markup)
    bot.register_next_step_handler(message, on_click) #on_click команда срабатывает один раз
    
def on_click(message):
    if message.text == 'перейти на сайт':
        bot.send_message(message.chat.id, 'website is open')
    elif message.text == 'удалить фото':
        bot.send_message(message.chat.id, 'deleted')
        
    

@bot.message_handler(content_types=['photo']) #content_types обрабатывает файлы и отвечает на них
def get_photo(message):
    markup = types.InlineKeyboardMarkup() #добавляет кнопку под сообщение 
    btn1 = types.InlineKeyboardButton('перейти на сайт', url='https://google.com') #какой текст будет в этой кнопке и сама ссылка
    btn2 = types.InlineKeyboardButton('удалить фото', callback_data='delete') #callback_data вызов некой функции
    btn3 = types.InlineKeyboardButton('изменить текст', callback_data='edit')
    
    markup.row(btn1) #row дизайн у кнопок
    markup.row(btn2, btn3)
    bot.reply_to(message, 'какое красивое фото', reply_markup=markup)


@bot.callback_query_handler(func=lambda callback: True) #описание функции для callback_data
def callback_message(callback):
    if callback.data == 'delete':
        bot.delete_message(callback.message.chat.id, callback.message.message_id - 1)
    elif callback.data == 'edit':
        bot.edit_message_text('edit text', callback.message.chat.id, callback.message.message_id)
        

bot.polling(none_stop=True)