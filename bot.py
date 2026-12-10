import os
from flask import Flask
import threading
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = os.environ.get("9270802763:AAHHqum4jwu5_FnqfyJo4yNqYtgqmHTvf2I")
SMARTLINK = "https://rbldlz.hottdatezone.com/?utm_source=da57dc555e50572d&ban=other&j5=1&j6=1&s1=253172&s2=2280067&s3=BossP18"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🔥 Smartlink e Join Hou 🔥", url=SMARTLINK)],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "👋 Welcome!\n\nIncome korte chaile niche Smartlink e Join Hou 👇",
        reply_markup=reply_markup
    )

async def any_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await start(update, context)

app_flask = Flask(name)
@app_flask.route('/')
def home():
    return "Bot Cholche!"

def run_flask():
    app_flask.run(host="0.0.0.0", port=10000)

if name == "main":
    threading.Thread(target=run_flask).start()
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, any_message))
    app.run_polling()
