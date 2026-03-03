import telebot
import sqlite3

bot = telebot.TeleBot('8593165728:AAGJySdqTRtknIM6TL_Q3Aj9bl8KayoG8o4')
name = ''


@bot.message_handler(commands=['start'])
def start(message):
    conn = sqlite3.connect('mraz.sql') #создание базы данных в файле
    cur = conn.cursor() #добавление курсора в файл
    
    cur.execute('CREATE TABLE IF NOT EXISTS users (id int auto_increment primary key, name varchar(50), pass varchar(50))') #выполнение таблицы в команде start
    conn.commit() #создание самой таблицы   
    cur.close() #закрытие курсора
    conn.close() #закрытие базы данных
    
    bot.send_message(message.chat.id, 'привет, сейчас зарегистрируем! введи свой имя')
    bot.register_next_step_handler(message, user_name)
    
def user_name(message):
    global name  #global позволяет работать с одной переменной в разных функциях одновременно 
    name = message.text.strip()
    bot.send_message(message.chat.id, 'введите пароль')
    bot.register_next_step_handler(message, user_pass)
    
    
def user_pass(message):
    password = message.text.strip()
    
    conn = sqlite3.connect('mraz.sql')
    cur = conn.cursor()
    
    cur.execute(f"INSERT INTO users (name, pass) VALUES ('%s', '%s')" % (name, password)) #f создает отформатированную строку в фигурных скобках, '%s' это некакая строка, name и password это подставляемые данные пользователем
    conn.commit()   
    cur.close()
    conn.close()
    
    markup = telebot.types.InlineKeyboardMarkup()
    markup.add(telebot.types.InlineKeyboardButton('список пользователей', callback_data='users'))
    bot.send_message(message.chat.id, 'пользователь зарегистрирован', reply_markup=markup)
    
@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    conn = sqlite3.connect('mraz.sql')
    cur = conn.cursor()
    
    cur.execute('SELECT * FROM users')
    users = cur.fetchall() #возвращает все найденные записи
    
    info = ''
    for el in users:
        info += f'имя: {el[1]}, пароль: {el[2]}\n'
    
    cur.close()
    conn.close()
 
    bot.send_message(call.message.chat.id, info)
    

bot.polling(none_stop=True)