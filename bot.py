import telebot
from telebot import types
import os
import time

TOKEN = os.getenv('TOKEN', '8352533782:AAHejoNIhEKNrM4k30mE-sllUr5eThdka-g')
WALLET = "UQBDcTrdHskPmyA4EY2Q2T5hz7Md_T5iGfIWgwrWx-zITpsm"
ADMIN = "@ShotSnos_support"
PHOTO = "https://t.me/ak3ic9/3"

bot = telebot.TeleBot(TOKEN)
print("✅ Бот запущен")

def menu():
    m = types.InlineKeyboardMarkup(row_width=1)
    m.add(
        types.InlineKeyboardButton("🔑 Функции", callback_data="func"),
        types.InlineKeyboardButton("👤 Профиль", callback_data="prof"),
        types.InlineKeyboardButton("🤔 О нас", url="https://telegra.ph/Vse-o-nas--Pravila-01-07"),
        types.InlineKeyboardButton("🏪 Магазин", callback_data="shop")
    )
    return m

@bot.message_handler(commands=['start'])
def start(m):
    bot.send_photo(m.chat.id, PHOTO, 
        "<b>Открой новые возможности с подпиской.</b>\n<b>Надоели обидчики? Так займись ими с нами.</b>",
        parse_mode='HTML', reply_markup=menu())

@bot.callback_query_handler(func=lambda call: True)
def cb(call):
    try:
        bot.delete_message(call.message.chat.id, call.message.message_id)
    except:
        pass
    
    if call.data == "func":
        bot.send_message(call.message.chat.id,
            "<b>💎 Нет подписки!</b>\n<b>Купи в магазине!</b>",
            parse_mode='HTML',
            reply_markup=types.InlineKeyboardMarkup().add(
                types.InlineKeyboardButton("🔙 Назад", callback_data="back")))
    
    elif call.data == "prof":
        user = call.from_user
        bot.send_message(call.message.chat.id,
            f"<b>👤 Профиль</b>\nID: <code>{user.id}</code>\nПодписка: Нет",
            parse_mode='HTML',
            reply_markup=types.InlineKeyboardMarkup().add(
                types.InlineKeyboardButton("🔙 Назад", callback_data="back")))
    
    elif call.data == "shop":
        m = types.InlineKeyboardMarkup(row_width=1)
        m.add(
            types.InlineKeyboardButton("1️⃣ День - 0.5$", callback_data="buy1"),
            types.InlineKeyboardButton("2️⃣ Месяц - 2.5$", callback_data="buy2"),
            types.InlineKeyboardButton("3️⃣ Навсегда - 5$", callback_data="buy3"),
            types.InlineKeyboardButton("🔙 Назад", callback_data="back")
        )
        bot.send_message(call.message.chat.id,
            "<b>🏪 Магазин</b>\n1. День — 0.5$\n2. Месяц — 2.5$\n3. Навсегда — 5$",
            parse_mode='HTML', reply_markup=m)
    
    elif call.data in ["buy1", "buy2", "buy3"]:
        price = {"buy1":"0.5","buy2":"2.5","buy3":"5"}[call.data]
        text = f"""<b>💳 Оплата {price}$</b>
Переведите {price} USDT (TRC20):
<code>{WALLET}</code>

💫 Другие способы оплаты:
{ADMIN}

После перевода нажмите ✅"""
        
        m = types.InlineKeyboardMarkup(row_width=2)
        m.add(
            types.InlineKeyboardButton("✅ Я оплатил", callback_data=f"pay{price}"),
            types.InlineKeyboardButton("📋 Копировать", callback_data="copy"),
            types.InlineKeyboardButton("🔙 Назад", callback_data="shop")
        )
        bot.send_message(call.message.chat.id, text, parse_mode='HTML', reply_markup=m)
    
    elif call.data == "copy":
        bot.send_message(call.message.chat.id,
            f"<code>{WALLET}</code>\nСкопируйте для перевода",
            parse_mode='HTML')
    
    elif call.data.startswith("pay"):
        bot.answer_callback_query(call.id, "❌ Платеж не найден", show_alert=True)
    
    elif call.data == "back":
        bot.send_photo(call.message.chat.id, PHOTO,
            "<b>Открой новые возможности с подпиской.</b>\n<b>Надоели обидчики? Так займись ими с нами.</b>",
            parse_mode='HTML', reply_markup=menu())

bot.polling()
