from telebot.types import InlineKeyboardButton, InlineKeyboardMarkup, CallbackQuery


def menu():
    markup = InlineKeyboardMarkup(row_width=2)

    btn1 = InlineKeyboardButton("Tarix yonalishlari", callback_data="tarix_yonalishlari")
    btn2 = InlineKeyboardButton("badiiy adabiyotlar", callback_data="badiiy_adabiyotlar")
    btn3 = InlineKeyboardButton("IT course", callback_data="it_course")
    btn4 = InlineKeyboardButton("IELTS course", callback_data="ielts_course")

    markup.add(btn1, btn2, btn3, btn4)

    return markup


def maktab_darsliklari_tugmalari():
    markup = InlineKeyboardMarkup(row_width=1)
    for i in range(1, 12):
        btn = InlineKeyboardButton(f" {i}- sinf darsliklari", callback_data=f"sinf_darsliklari|{i}")
        markup.add(btn)

    back = InlineKeyboardButton("go back", callback_data="go back")
    markup.add(back)
    return markup
