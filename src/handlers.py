from telegram import Update

from telegram.ext import ContextTypes

from keyboards import main_menu
from constants import MAIN_PHOTO


WELCOME_TEXT = """
🤖 Server Health Monitor

WELCOME!

Select a section.
"""


async def start(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
):

    with open(MAIN_PHOTO, "rb") as photo:

        await update.message.reply_photo(
            photo=photo,
            caption=WELCOME_TEXT,
            reply_markup=main_menu(),
        )