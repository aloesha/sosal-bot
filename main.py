from os import getenv
import asyncio #асихронные функции
from aiogram import Bot, Dispatcher
from dotenv import load_dotenv
#from handlers.routes import router #импорт из отдельного файла
#from handlers.routes2 import router
#from handlers.routes3 import router
#from handlers.routes4 import router
from handlers.routes5 import router, notifier

load_dotenv() #подгрузка из файла .env будет происходить корректно
TOKEN = getenv('BOT_TOKEN')

dp = Dispatcher()
dp.include_router(router)


async def main():
    bot = Bot(token=TOKEN)
    
    asyncio.create_task(notifier(bot))
    
    print('start..')
    await dp.start_polling(bot) #await - ожидание выполнение команды


if __name__ ==  '__main__':
    asyncio.run(main()) #запускает асинхронную функкцию main
    
