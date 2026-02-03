from aiogram import F, Router
from aiogram.types import Message
from aiogram.filters import CommandStart, Command
from aiogram.fsm.state import State, StatesGroup
from aiogram.utils.markdown import hlink

import app.keyboards as kb

router = Router()


class Register(StatesGroup):
    name = State()
    age = State()
    number = State()

text = hlink('NikiBossX', 'https://t.me/NikiBossX')

@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer("Привет 👋\nТы здесь, чтобы получить доступ к гайду по запуску\nонлайн-проекта 💻✨\n"
                        "Без хаоса и лишних шагов — всё по порядку.", reply_markup=kb.main)


@router.message(Command('help'))
async def cmd_help(message: Message):
    await message.answer('Вы нажали на кнопку помощи')


@router.message(F.text == 'первый шаг')
async def catalog(message: Message):
    await message.answer("""Этот гайд создан, чтобы навести порядок в запуске онлайн-проекта 📘
Он помогает разложить процесс по шагам и убрать хаос, когда непонятно, с чего начать и что делать дальше.

Доступ включает закрытый канал 🔒 —
там практические пояснения и сопровождение к гайду, чтобы не теряться по ходу работы.""", reply_markup=kb.sag2)


@router.message(F.text == 'второй шаг')
async def catalog(message: Message):
    await message.answer("""Стоимость доступа:
— 690 ₽ картой 💳
— 8 USDT ₮ криптой 💎""", reply_markup=kb.sag3)


@router.message(F.text == 'третий шаг')
async def catalog(message: Message):
    await message.answer("""Выбери удобный способ оплаты 👇

🔘 Оплатить картой 💳
🔘 Оплатить USDT ₮💎""", reply_markup=kb.sag4)


@router.message(F.text == 'четвертый шаг')
async def catalog(message: Message):
    await message.answer("""После оплаты отправь 📩
📸 скрин оплаты
👤 свой ник в Telegram

Сюда 👉@NikiBossX""", reply_markup=kb.sag5)


@router.message(F.text == 'Оплатить картой 💳')
async def catalog(message: Message):
    await message.answer(f"""Сумма: 690 ₽

Перевод по номеру карты:
💳 5536 9141 9566 1370
Получатель: Бурылов Андрей Андреевич

Если удобнее — можно перевести по СБП:
📱 79523344476
Получатель: Бурылов Андрей Андреевич


После оплаты отправь 📩
📸 скрин перевода
👤 свой ник в Telegram

Сюда 👉@NikiBossX""")

@router.message(F.text == 'Оплатить USDT ₮💎')
async def catalog(message: Message):
    await message.answer('t.me/send?start=IVmehsoyFoq6')
