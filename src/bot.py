from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    filters,
)

from config import BOT_TOKEN

from handlers import start
from callbacks import button_handler


def main():

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(
        CommandHandler(
            "start",
            start,
        )
    )

    app.add_handler(
        CommandHandler(
            "welcome",
            start,
        )
    )

    app.add_handler(
        CallbackQueryHandler(
            button_handler,
        )
    )

    # Запасной вариант: если новый пользователь напишет что угодно
    # (не команду), а не нажмёт кнопку "START" — тоже показываем главное меню
    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            start,
        )
    )

    print("===================================")
    print("🤖 Server Health Monitor Bot")
    print("Status : ONLINE")
    print("===================================")

    app.run_polling()


if __name__ == "__main__":
    main()