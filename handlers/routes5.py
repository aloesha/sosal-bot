from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message
from aiogram import Bot
import asyncio

router = Router()


subscribes = set()

async def notifier(bot: Bot):
    while True:
        if subscribes:
            for user_id in list(subscribes):
                try:
                    await bot.send_message(user_id, 'ваше стандартное сообщение')
                except Exception:
                    pass
                
        await asyncio.sleep(10)

@router.message(Command('start'))
async def start(message: Message):
    await message.answer(
        'привет\n'
        'я могу помочь с рассылкой\n'
        'команды:\n'
        '/subscribe - подписаться на уведомления\n'
        '/unsubscribe - отписка\n'
        '/subscribes - список подписчиков\n'
    )
    

@router.message(Command('subscribe'))
async def subscribe(message: Message):
    user_id = message.from_user.id
    
    subscribes.add(user_id)
    
    await message.answer('вы подписали')
    
    
@router.message(Command('unsubscribe'))
async def unsubscribe(message: Message):
    user_id = message.from_user.id
    
    subscribes.discard(user_id)
    
    await message.answer('вы отписали от подписки')
    
    
@router.message(Command('subscribes'))
async def subscribes_cmd(message: Message):
    if not subscribes:
        await message.answer('пока никого нет')
        return
    
    text = 'подписчики\n'
    for uid in subscribes:
        text += f'{uid}\n'
    await message.answer(text)