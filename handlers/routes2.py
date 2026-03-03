from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import (
    Message,
    CallbackQuery,
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton
)
from forms.user import Form
from aiogram.fsm.context import FSMContext
from aiogram import Bot
from aiogram.types import FSInputFile

router = Router()


@router.message(Command('start'))
async def start(message: Message, state: FSMContext):
    await message.answer('давайте начнем заполнять анкету!\nсперва введите ваше имя:')
    await state.set_state(Form.name)

    
@router.message(Command('cancel'))
async def cancel_form(message: Message, state: FSMContext):
    await state.clear()
    await message.answer('анкета отклонена')


@router.message(Form.name, F.text)
async def process_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    
    await message.answer('отлично\nа теперь введите возраст:')
    await state.set_state(Form.age)


@router.message(Form.age, F.text)
async def process_age(message: Message, state: FSMContext):
    if not message.text.isdigit(): #isdigit с помощью него можно узнавать было ли сообщение числом или нет
        await message.answer('возраст должен быть числом')
        return
    
    if int(message.text) < 1 or int(message.text) > 100:
        await message.answer('указан не существующий возраст')
        return
    
    await state.update_data(age=int(message.text))
    
    await message.answer('отлично\nа теперь введите email:')
    await state.set_state(Form.email)
    

@router.message(Form.email, F.text)
async def process_age(message: Message, state: FSMContext):
    email_rext = message.text
    if '@' not in email_rext or '.' not in email_rext: 
        await message.answer('email не корректный')
        return
    
    await state.update_data(email=email_rext)
    
    data = await state.get_data()
    name = data['name']
    age = data['age']
    email = data['email']
    
    await message.answer(f'анкета готова\nимя: {name}\nвозраст: {age}\nпочта: {email}')
    await state.clear()
    
    
@router.message(F.photo)
async def process_photo(message: Message):
    photo = message.photo[-1]
    file_id = photo.file_id
    
    await message.answer(
        f'вы отправили фото\nID photo: <code>{file_id}</code>',
        parse_mode='HTML'
    )
    
    await message.answer_photo(file_id, caption='вот ваше фото')
        

@router.message(F.video)
async def process_video(message: Message):
    video = message.video
    file_id = video.file_id
    duration = video.duration
    
    await message.answer(
        f'вы отправили видео\nID video: <code>{file_id}</code>\nдлительность:<code>{duration}</code>',
        parse_mode='HTML'
    )
    
    await message.answer_video(file_id, caption='вот ваше видео')
    

@router.message(F.animation)
async def process_animation(message: Message):
    animation = message.animation
    
    await message.answer(
        f'вы отправили анимацию\nID animation: <code>{animation.file_id}</code>',
        parse_mode='HTML'
    )
    
    await message.answer_video(animation.file_id, caption='вот ваше видео')
    

@router.message(F.document)
async def process_document(message: Message, bot: Bot):
    document = message.document
    file_id = document.file_id
    
    file = await bot.get_file(file_id)
    file_path = file.file_path
    
    local_path = f'downloads/{document.file_name}'
    
    await bot.download_file(file_path=file_path, destination=local_path)
    
    await message.answer('файл сохранен')
    
    
@router.message(Command('file'))
async def send_file(message: Message):
    file = FSInputFile('files/example.txt')
    
    await message.answer_document(file)