from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import (
    Message,
    CallbackQuery,
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton)

router = Router()


def get_main_reply_keyboard():
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text='/about')],
            [KeyboardButton(text='старт'), KeyboardButton(text='помощь')]
        ], #описание кнопок около клавиатуры
        resize_keyboard=True
    )
    
    return keyboard



def get_main_inline_keyboard():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text='открыть сайт', url='https://google.com')], #url позволяет кнопке быть ссылкой
            [InlineKeyboardButton(text='подробнее', callback_data = 'info_more')]
        ] #описание кнопок под сообщением
    )
    
    return keyboard


@router.callback_query(lambda c: c.data == 'info_more')
async def process_more_info(callback: CallbackQuery):
    await callback.message.answer('вот более подробная информация')
    await callback.answer()

@router.message(Command('start'))
@router.message(F.text.lower() == 'старт') #F позволяет работать с текстом в сообщениях
async def start(message: Message):
    await message.answer(
    'привет! _я_ *простой* бот для _тебя_\n\nнапиши /help для помощи',
    parse_mode='Markdown') #parse_mode='Markdown' позволяет выделять текст разным шрифтом
    
    
@router.message(Command('help'))
async def help(message: Message):
    await message.answer(
    "команды: \n<b>/start</b> - запустить бот\n<i>/help</i> - список <a href='https://google.com'>команд</a>\n/about - про нас",
    parse_mode="HTML",
    reply_markup=get_main_reply_keyboard()) #то же самое что и Markdown, но с помощью html тегов, reply_markup вызывает кнопки

    
@router.message(Command('about'))
async def about(message: Message):
    await message.answer(f'это команда про бота. твое имя: {message.from_user.full_name}', reply_markup=get_main_inline_keyboard())
    
    
@router.message()
async def mess(message: Message):
    await message.answer('text message')