import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

# 🔑 Token ko environment variable se lo
BOT_TOKEN = os.getenv("8581608668:AAG28bpUhN3u9pSse8Fr3nn-ZV5Lh7tETXM")

# Channel link
CHANNEL_LINK = "https://t.me/+X6qW0lrUzN5hYzA9"

# /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Please type your name")

# Name receive karne ke liye
async def get_name(update: Update, context: ContextTypes.DEFAULT_TYPE):
    name = update.message.text

    keyboard = [[InlineKeyboardButton("✅ Join My Channel", url=CHANNEL_LINK)]]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        text=f"Hello {name} 😊\n\nClick the button below to join our channel",
        reply_markup=reply_markup
    )

# Main function
def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, get_name))

    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
