from telebot import TeleBot
from telebot.types import Message, CallbackQuery
from buttons import menu, maktab_darsliklari_tugmalari

bot = TeleBot('7507919512:AAHI82WSZ4k8qR7keRnssAQrCvry7jEB88Q')


@bot.message_handler(commands=['start'])
def start(message: Message):
    chat_id = message.chat.id
    full_name = message.from_user.full_name
    bot.send_message(chat_id, f"Xush kelibsiz! {full_name}",
                     reply_markup=menu())


@bot.callback_query_handler(func=lambda call: call.data == "maktab_darsliklari")
def maktab_darsliklari(call: CallbackQuery):
    chat_id = call.message.chat.id
    bot.answer_callback_query(
        call.id,
        "tugma bosildi"
    )
    bot.edit_message_text(
         'siz maktab darsliklarini kormochisiz!!',
          chat_id,
          call.message.message_id,
         reply_markup=maktab_darsliklari_tugmalari()
    )
    













bot.infinity_polling()