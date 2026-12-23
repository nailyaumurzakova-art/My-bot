from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters.command import Command
router = Router()

IMAGE = "https://www.google.com/imgres?q=zamin%20school&imgurl=https%3A%2F%2Flookaside.fbsbx.com%2Flookaside%2Fcrawler%2Finstagram%2Fzamin_maktabi%2Fprofile_pic.jpg&imgrefurl=https%3A%2F%2Fwww.instagram.com%2Fzamin_maktabi%2F&docid=vm7O5UAbhMu1WM&tbnid=1Fr2UDccAB0UCM&vet=12ahUKEwiD8oiCtdyYAxXAQ_EDHehnLAoQnPAOegQILhAA..i&w=640&h=640&hcb=2&ved=2ahUKEwiD8oiCtdyYAxXAQ_EDHehnLAoQnPAOegQILhAA"



@router.message(F.sticker)
async def command_sticker(message: Message):
    await message.answer_sticker("CAACAgIAAxkBAAMTayIifwABQizTSGgWcq-_NhgZvY5aAAINAAPANk8TpPnh9NR4jVM9BA")


@router.message(F.text)
async def get_text(message: Message):
    if message.text[0].isdigit():
        code = eval(message.text)
        await message.answer(f"{message.text}={code}")
    elif message.text == "hi" or message.text == "salom":
        await message.reply("Hi 👋 nima gap")
    elif message.text == "nima gap":
        await message.reply("nima gap 😅")


@router.message(F.photo)
async def get_photo(message: Message):
    await message.answer_photo(IMAGE, captoin="Yaxshi rasm")

@router.message(Command("Zamin"))
async def command_zamin(message: Message):
    await message.answer_photo("Zamin eng yahshi maktab")