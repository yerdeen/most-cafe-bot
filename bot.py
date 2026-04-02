import asyncio
import logging
import os

from dotenv import load_dotenv

load_dotenv()

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message

from gemini import ask_gemini

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(Command("start"))
async def handle_start(message: Message):
    await message.answer(
        "Most Cafe-ге қош келдіңіз! ☕\n\n"
        "Мен кафенің көмекші ботымын. Маған кез келген сұрақ қоюыңызға болады:\n"
        "• Меню және бағалар\n"
        "• Жұмыс уақыты\n"
        "• Мекенжай\n"
        "• Жеткізу\n"
        "• WiFi, тұрақ, брондау\n\n"
        "Жай ғана сұрағыңызды жазыңыз!"
    )


@dp.message(Command("help"))
async def handle_help(message: Message):
    await message.answer(
        "Сұрақ мысалдары:\n\n"
        "• Жұмыс уақыты қандай?\n"
        "• Менюде не бар?\n"
        "• Кофе бағалары қанша?\n"
        "• Жеткізу бар ма?\n"
        "• WiFi пароль қандай?\n"
        "• Қайда орналасқан?\n"
        "• Брондау қалай жасаймын?"
    )


@dp.message(F.text)
async def handle_message(message: Message):
    response = await ask_gemini(message.text)
    await message.answer(response)


async def main():
    logging.basicConfig(level=logging.INFO)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
