from aiogram import Router
from aiogram.types import Message
from datetime import datetime
from keyboards.reply import main_menu
from aiogram.filters.command import Command, CommandStart

router = Router()

ZAMIN_IMG = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTCq1JK4t2dvmHngXyU3cQOYqcAmbvcRer-ZkxL47mD9w&s=10"
@router.message(Command("zamin"))
async def command_zamin(message: Message):
    await message.answer_photo(ZAMIN_IMG, caption="Xususiy maktab Zamin School\n Toshkent, Yangihayot tumani\n ☎️ +998 55 510 2202.")

@router.message(CommandStart())
async def command_start(message: Message):
    await message.answer("Assalomu aleykum, Bot'ga hush kelibsiz", reply_markup=main_menu)


@router.message(Command("help"))
async def command_help(message: Message):
    await message.answer("Sizga nima yordam bera olaman?")

@router.message(Command("about"))
async def command_about(message: Message):
    print(message.text)
    await message.answer("Nailya Umurzakova, 15 yosh")

@router.message(Command("time"))
async def command_time(message: Message):
    now = datetime.now()
    sana = now.strftime("%d.%m.%Y")
    vaqt = now.strftime("%H:%M")
    await message.answer(f"Sana: {sana}\n" f"Vaqt: {vaqt}")

