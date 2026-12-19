import json
import os
import random
from pathlib import Path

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
    "/riddle — загадка мандрівника\n"
    "/dice — кинути кубик долі\n\n"
    "Надішли будь-яке повідомлення — отримаєш пораду з Word або підтримку."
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

DEFAULT_REPLIES = [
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

MOOD_REPLIES = {
    "втомився": "Схоже, тобі потрібен перепочинок. Зроби паузу й подбай про себе.",
    "радію": "Як чудово! Нехай ця радість надихає тебе на нові звершення.",
    "боюся": "Розумію, іноді буває страшно. Зроби маленький крок — ти впораєшся.",
}

RIDDLES = [
    {
        "question": "Я веду тебе крізь ліси й гори, хоча сама не рухаюся. На мені позначені дороги. Що я?",
        "answer": "мапа",
    },
    {
        "question": "Без ніг біжить, без голосу шумить і мандрівника напуває. Що це?",
        "answer": "річка",
    },
    {
        "question": "Уночі вказує шлях мандрівникам, хоч сама висить високо в небі. Що це?",
        "answer": "зірка",
    },
    {
        "question": "Маю стрілку, але не шию; допомагаю мандрівникові знайти північ. Що це?",
        "answer": "компас",
    },
]

USER_DATA_FILE = Path(__file__).with_name("user_data.json")


def load_users():
    if not USER_DATA_FILE.exists():
        return {}
    with USER_DATA_FILE.open(encoding="utf-8") as data_file:
        users = json.load(data_file)
    if not isinstance(users, dict):
        raise ValueError("User data must contain a JSON object")
    return users


users = load_users()


def save_users():
    temporary_file = USER_DATA_FILE.with_suffix(".json.tmp")
    with temporary_file.open("w", encoding="utf-8") as data_file:
        json.dump(users, data_file, ensure_ascii=False, indent=2)
    os.replace(temporary_file, USER_DATA_FILE)


def get_or_create_user(message):
    user_id = str(message.from_user.id)
    record = users.get(user_id)
    if record is None:
        record = {
            "state": "idle",
            "solved_riddles": 0,
            "current_riddle": None,
        }
        users[user_id] = record
        save_users()
    else:
        updated = False
        if "solved_riddles" not in record:
            record["solved_riddles"] = 0
            updated = True
        if "current_riddle" not in record:
            record["current_riddle"] = None
            updated = True
        if "state" not in record:
            record["state"] = "idle"
            updated = True
        if updated:
            save_users()
    return record


@bot.message_handler(commands=["start"])
def handle_start(message):
    bot.send_message(message.chat.id, START_TEXT)


@bot.message_handler(commands=["help"])
def handle_help(message):
    bot.send_message(message.chat.id, HELP_TEXT)


@bot.message_handler(commands=["media_guide"])
def handle_media_guide(message):
    bot.send_message(message.chat.id, MEDIA_GUIDE_TEXT)


@bot.message_handler(commands=["riddle"])
def handle_riddle(message):
    record = get_or_create_user(message)
    record["current_riddle"] = random.choice(RIDDLES)
    record["state"] = "waiting_for_riddle_answer"
    save_users()
    bot.send_message(message.chat.id, record["current_riddle"]["question"])


@bot.message_handler(commands=["dice"])
def handle_dice(message):
    roll = random.randint(1, 6)
    bot.send_message(
        message.chat.id,
        f"🎲 Кубик долі показав: {roll}! Твоя удача зростає.",
    )


@bot.message_handler(func=lambda message: True)
def handle_any_message(message):
    record = get_or_create_user(message)
    text = (message.text or "").strip().lower()

    if (
        record["state"] == "waiting_for_riddle_answer"
        and record["current_riddle"] is not None
    ):
        if text == record["current_riddle"]["answer"].strip().lower():
            record["solved_riddles"] += 1
            record["current_riddle"] = None
            record["state"] = "idle"
            save_users()
            bot.send_message(
                message.chat.id,
                f"Вітаю, правильна відповідь! Ти розгадав(ла) "
                f"{record['solved_riddles']} загадок загалом.",
            )
        else:
            bot.send_message(
                message.chat.id,
                "Не зовсім так! Спробуй ще раз або подумай уважніше!",
            )
        return

    for mood, reply in MOOD_REPLIES.items():
        if mood in text:
            bot.send_message(message.chat.id, reply)
            return

    reply = random.choice(DEFAULT_REPLIES)
    bot.send_message(message.chat.id, reply)

if __name__ == "__main__":
    bot.set_my_commands(
        [
            types.BotCommand("start", "Почати"),
            types.BotCommand("help", "Довідка"),
            types.BotCommand("app", "Відкрити екран провідника"),
            types.BotCommand("media_guide", "Поради щодо медіа у Word"),
            types.BotCommand("riddle", "Загадка мандрівника"),
            types.BotCommand("dice", "Кинути кубик долі"),
        ]
    )
    print("Бот успішно запущений і слухає повідомлення...")
    bot.polling()
