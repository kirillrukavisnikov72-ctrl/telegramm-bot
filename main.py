from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)
import os

BOT_TOKEN = os.getenv("BOT_TOKEN")

GROUP_LINK = "https://t.me/Pavlodar1"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📍 Я из Павлодара", callback_data="pavlodar")],
        [InlineKeyboardButton("🌍 Я из другого города", callback_data="other")],
        [InlineKeyboardButton("ℹ️ О группе", callback_data="about")],
    ]

    await update.message.reply_text(
        "👋 Привет!\n\n"
        "Добро пожаловать в бот для поиска новых знакомств из Павлодара.\n\n"
        "Выбери действие ниже 👇",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "pavlodar":
        await query.edit_message_text(
            f"🎉 Отлично!\n\nВот ссылка на нашу группу:\n{.https://t.me/Pavlodar1}"
        )

    elif query.data == "other":
        await query.edit_message_text(
            "😔 Пока группа предназначена только для жителей Павлодара."
        )

    elif query.data == "about":
        await query.edit_message_text(
            "📌 Здесь люди из Павлодара общаются, знакомятся и находят новых друзей."
        )


def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(buttons))

    print("Бот запущен...")
    app.run_polling()


if __name__ == "__main__":
    main()
