import random

import telebot

from config import BOT_TOKEN

bot = telebot.TeleBot(BOT_TOKEN)
from telebot import types

MINIAPP_URL = "https://gontazhevskyimatvii2211-jpg.github.io/Telegrambot1/miniapp/index.html"

@bot.message_handler(commands=["app"])
def handle_app(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    # Створюємо спеціальний об'єкт WebAppInfo з HTTPS адресою
    web_app = types.WebAppInfo(url=MINIAPP_URL)
    # Створюємо кнопку клавіатури з параметром web_app
    button = types.KeyboardButton(text="Відкрити екран асистента 🗺️", web_app=web_app)
    markup.add(button)
    bot.send_message(
        message.chat.id,
        "Тисни кнопку нижче, щоб відкрити свій персональний екран провідника:",
        reply_markup=markup
    )

import json

@bot.message_handler(content_types=["web_app_data"])

def handle_web_app_data(message):

    # Отримуємо сирий рядок JSON з message.web_app_data.data

    raw_data = message.web_app_data.data

    # Перетворюємо рядок на словник Python

    payload = json.loads(raw_data)

    if payload.get("type") == "quest":
        task = payload.get("task", "")
        reply = (
        f"🎯 Провідник зафіксував твій вибір із застосунку!\n\n"
        f"Активне завдання:\n«{task}»\n\n"
        f"Вирушай у дорогу! Бажаю успіху."
        )

    else:
        reply = "Отримано дані невідомого формату з застосунку."

    bot.send_message(message.chat.id, reply)


HELP_TEXT = (
    "Я помічник з роботи в Microsoft Word. Ось що вмію:\n\n"
    "/start — познайомитися з помічником\n"
    "/help — показати цю довідку\n"
    "/media_guide — рекомендації щодо зображень, таблиць і інших об’єктів у документі\n\n"
    "Надішли будь-яке повідомлення — отримаєш випадкову пораду з Word."
)

START_TEXT = (
    "Привіт! Я твій помічник з Microsoft Word.\n\n"
    "Допоможу з оформленням документів: стилі, заголовки, зміст, "
    "таблиці, поля сторінки, гарячі клавіші та перевірка правопису.\n\n"
    "Напиши /help, щоб побачити команди, або просто надішли повідомлення — "
    "підкажу корисну дію в Word."
)

MEDIA_GUIDE_TEXT = (
    "Рекомендації щодо медіа в Word:\n\n"
    "• Зображення вставляй через «Вставлення» → «Зображення». "
    "Після вставки обери обтікання текстом (наприклад, «Навколо рамки»).\n"
    "• Великі фото стискай перед вставкою, щоб документ не став важким.\n"
    "• Скріншоти зручно додавати через «Вставлення» → «Знімок екрана».\n"
    "• Для схем і блок-схем використай «Вставлення» → «Фігури» або SmartArt.\n"
    "• Таблиці: «Вставлення» → «Таблиця». Заголовки рядка закріплюй "
    "через «Макет» → «Повторювати рядки заголовків».\n"
    "• Підпис до рисунка: клацни зображення правою кнопкою → «Вставити підпис».\n"
    "• Відео в документі краще не вбудовувати повністю — дай посилання або значок із гіперпосиланням."
)

GUIDE_REPLIES = [
    "Щоб швидко зберегти документ у Word, натисни Ctrl+S.",
    "Ctrl+B робить текст жирним, Ctrl+I — курсивом, Ctrl+U — підкресленим.",
    "Для нового абзацу натисни Enter, для розриву рядка без нового абзацу — Shift+Enter.",
    "Ctrl+C копіює, Ctrl+X вирізає, Ctrl+V вставляє. Ctrl+Z скасовує останню дію.",
    "Щоб знайти текст у документі, використай Ctrl+F. Заміна — Ctrl+H.",
    "Стилі на вкладці «Основне» допомагають оформити заголовки однаково в усьому файлі.",
    "Нумерацію сторінок додай через «Вставлення» → «Номер сторінки».",
    "Щоб вставити зміст, спочатку застосуй стилі заголовків, потім «Посилання» → «Зміст».",
    "Двічі клацни по лінійці або полю сторінки, щоб швидко змінити поля документа.",
    "Ctrl+A виділяє весь текст. Після цього можна змінити шрифт або міжрядковий інтервал.",
    "Щоб вставити таблицю, відкрий «Вставлення» → «Таблиця» і обери кількість рядків і стовпців.",
    "Перевір орфографію: вкладка «Рецензування» → «Правопис і граматика» або клавіша F7.",
]


@bot.message_handler(commands=["start"])
def handle_start(message):
    bot.send_message(message.chat.id, START_TEXT)


@bot.message_handler(commands=["help"])
def handle_help(message):
    bot.send_message(message.chat.id, HELP_TEXT)


@bot.message_handler(commands=["media_guide"])
def handle_media_guide(message):
    bot.send_message(message.chat.id, MEDIA_GUIDE_TEXT)


@bot.message_handler(func=lambda message: True)
def handle_any_message(message):
    reply = random.choice(GUIDE_REPLIES)
    bot.send_message(message.chat.id, reply)

if __name__ == "__main__":
    print("Бот успішно запущений і слухає повідомлення...")
    bot.polling()
