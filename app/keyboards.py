from aiogram.types import (ReplyKeyboardMarkup, KeyboardButton,
                           InlineKeyboardMarkup, InlineKeyboardButton)

main = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text='первый шаг')]],
                           resize_keyboard=True)


sag2 = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text='второй шаг')]],
                           resize_keyboard=True)


sag3 = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text='третий шаг')]],
                           resize_keyboard=True)

sag4 = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text='четвертый шаг')]],
                           resize_keyboard=True)

sag5 = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text='Оплатить картой 💳')],
                                     [KeyboardButton(text='Оплатить USDT ₮💎')]],
                           resize_keyboard=True)
