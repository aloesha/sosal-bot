from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, FSInputFile

router = Router()

# ---

import aiohttp

async def get_product(product_id):
    url = f'https://fakestoreapi.com/products/{product_id}'
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as resp:
            if resp.status == 404:
                return None
            
            data = await resp.json()
            return data

# ---


@router.message(Command('start'))
async def start(message: Message):
    await message.answer(
        'привет я простой бот магазин\nвведите команду: /product ID\n\nпример: <b>/product 1</b>',
        parse_mode='HTML'
    )


@router.message(Command('product'))
async def get_product_cmd(message: Message):
    parts = message.text.strip().split()
    
    # /product 23 some - exemple
    if len(parts) != 2:
        await message.answer('неверно указана команда')
        return
    
    product_id = parts[1]
    if not product_id.isdigit():
        await message.answer('ID товара не введено')
        return
    
    await message.answer(f'ищу товар с id: {product_id}')
    
    try:
        product = await get_product(int(product_id))
    except Exception:
        await message.answer('не удалось обратиться к серверу')
        return
    
    if product is None:
        await message.answer('этот товар не существует')
        return
    
    title = product.get('title', 'без названия')
    price = product.get('price', '-')
    description = product.get('description', 'без description')
    category = product.get('category', 'без category')
    image = product.get('image')
    
    text = (
        f'<b>{title}</b>\n\n'
        f'категории: <i>{category}$</i>\n\n'
        f'цена: <b>{price}$</b>\n\n'
        f'{description}'
    )
    
    photo = FSInputFile('ептмать.png')
    await message.answer_photo(photo=photo, caption=text, parse_mode='HTML')
    
    
    # if image:
    #     await message.answer_photo(photo=image, caption=text, parse_mode='HTML')
    # else:
    #     await message.answer(text, parse_mode='HTML')