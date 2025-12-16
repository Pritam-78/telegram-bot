from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

# 🔑 Yahan apna BOT TOKEN dalo
BOT_TOKEN = "8581608668:AAG28bpUhN3u9pSse8Fr3nn-ZV5Lh7tETXM"

# /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Please type your name")

# Name receive karne ke liye
async def get_name(update: Update, context: ContextTypes.DEFAULT_TYPE):
    name = update.message.text

    await update.message.reply_text(
        f"Hello {name} 😊\n\nJoin my channel 👇\nhttps://t.me/+X6qW0lrUzN5hYzA9"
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
