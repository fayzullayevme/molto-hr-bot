import telebot
from telebot import types
import os

TOKEN = "8497862449:AAFY0j6LgDMDrO6ErzztDA_WsiLdAOETaSE"
ADMIN_ID = 313207272  # bu yerga o'zingizning Telegram ID

bot = telebot.TeleBot(TOKEN)
user_data = {}

# /start
@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("Биз ҳақимизда", "Бўш иш ўринлари")
    markup.add("Ходимлар учун", "HR билан боғланиш")
    markup.add("Анкета тўлдириш")

    text = (
        "Ассалому алайкум!\n"
        "Сиз Molto Caldo премиум брендининг расмий HR botидасиз.\n"
        "Илтимос, танланг:"
    )

    bot.send_message(message.chat.id, text, reply_markup=markup)

# INFO tugmalar
@bot.message_handler(func=lambda m: m.text == "Биз ҳақимизда")
def about(m):
    bot.send_message(m.chat.id, "Molto Caldo — премиум сифатли бренд.")

@bot.message_handler(func=lambda m: m.text == "Бўш иш ўринлари")
def jobs(m):
    bot.send_message(m.chat.id, "Ҳозирда мавжуд вакансиялар янгиланмоқда.")

@bot.message_handler(func=lambda m: m.text == "Ходимлар учун")
def staff(m):
    bot.send_message(m.chat.id, "Ходимлар учун маълумотлар HR бўлими орқали берилади.")

@bot.message_handler(func=lambda m: m.text == "HR билан боғланиш")
def hr_contact(m):
    bot.send_message(m.chat.id, "📞 HR: +998 XX XXX XX XX")

# ANKETA
@bot.message_handler(func=lambda m: m.text == "Анкета тўлдириш")
def form_start(m):
    user_data[m.chat.id] = {}
    bot.send_message(m.chat.id, "Илтимос, исмингизни киритинг:")

@bot.message_handler(func=lambda m: m.chat.id in user_data and 'name' not in user_data[m.chat.id])
def get_name(m):
    user_data[m.chat.id]['name'] = m.text
    bot.send_message(m.chat.id, "Фамилиянгизни киритинг:")

@bot.message_handler(func=lambda m: m.chat.id in user_data and 'surname' not in user_data[m.chat.id])
def get_surname(m):
    user_data[m.chat.id]['surname'] = m.text
    bot.send_message(m.chat.id, "Телефон рақамингизни киритинг:")

@bot.message_handler(func=lambda m: m.chat.id in user_data and 'phone' not in user_data[m.chat.id])
def get_phone(m):
    user_data[m.chat.id]['phone'] = m.text
    d = user_data[m.chat.id]

    admin_text = (
        "🧾 Янги анкета:\n\n"
        f"👤 Исм: {d['name']}\n"
        f"👤 Фамилия: {d['surname']}\n"
        f"📞 Телефон: {d['phone']}"
    )

    bot.send_message(ADMIN_ID, admin_text)

    bot.send_message(
        m.chat.id,
        "Раҳмат! ☺️\n"
        "Сизнинг аризангиз Molto Caldo HR бўлимига юборилди.\n"
        "Сиз билан боғланамиз."
    )

    del user_data[m.chat.id]

bot.infinity_polling()
