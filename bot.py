import telebot
from telebot import types
from config import TOKEN
from database import Database

bot = telebot.TeleBot(TOKEN)
db = Database()

@bot.message_handler(commands=['start'])
def start(message):
    db.add_user(message.chat.id)

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("🛒 Products", "🧺 Cart")

    bot.send_message(
        message.chat.id,
        "Welcome to our shop 👋",
        reply_markup=markup
    )

@bot.message_handler(func=lambda m: m.text == "🛒 Products")
def products(message):
    products = db.get_products()

    if not products:
        bot.send_message(message.chat.id, "No products yet.")
        return

    for p in products:
        markup = types.InlineKeyboardMarkup()
        btn = types.InlineKeyboardButton(
            "Add to cart",
            callback_data=f"add_{p[0]}"
        )
        markup.add(btn)

        bot.send_message(
            message.chat.id,
            f"{p[1]} - ${p[2]}",
            reply_markup=markup
        )

@bot.callback_query_handler(func=lambda call: call.data.startswith("add_"))
def add_to_cart(call):
    product_id = int(call.data.split("_")[1])
    db.add_to_cart(call.message.chat.id, product_id)
    bot.answer_callback_query(call.id, "Added to cart ✅")

@bot.message_handler(func=lambda m: m.text == "🧺 Cart")
def cart(message):
    items = db.get_cart(message.chat.id)

    if not items:
        bot.send_message(message.chat.id, "Your cart is empty.")
        return

    text = "🧺 Your cart:\n\n"
    total = 0
    for name, price in items:
        text += f"- {name}: ${price}\n"
        total += price

    text += f"\nTotal: ${total}"
    bot.send_message(message.chat.id, text)

bot.infinity_polling()
