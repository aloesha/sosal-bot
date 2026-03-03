import telebot
import requests
import json

bot = telebot.TeleBot('8593165728:AAGJySdqTRtknIM6TL_Q3Aj9bl8KayoG8o4')
API = 'df3005af69bbbe71d3f647acc76c9c44' #обращение к аккаунту на сайте openweathermap


@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, 'привет рад тебя видеть! напиши название города')
    
    
@bot.message_handler(content_types=['text'])
def get_weather(message):
    city = message.text.strip().lower()
    res = requests.get(f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API}&units=metric') #ключ 
    if res.status_code == 200:
        data = json.loads(res.text) #получение полного текста с сайта
        temp = data['main']['temp'] #получение информации из текста
        bot.reply_to(message, f'сейчас погода: {temp}') #обращение к тексту и выбор правильного ответа
    
        image = 'photo.png' if temp > 5.0 else 'ептмать.png' #условие для отправки картинки
        file = open('./' + image, 'rb')
        bot.send_photo(message.chat.id, file)
    else:
        bot.reply_to(message, f'Город указан неверно')

bot.polling(none_stop=True)