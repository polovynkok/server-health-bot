from telegram import Update
from telegram.ext import ContextTypes

from keyboards import (
    main_menu,
    server_menu,
    docker_menu,
    container_menu,
)

from server import get_server_status

from docker_status import (
    docker_overview,
    get_containers,
    get_container_info,
)

from handlers import WELCOME_TEXT
from constants import MAIN_PHOTO


async def show_photo_menu(query, caption, reply_markup):
    """
    Показывает главное меню как фото с подписью.
    Предыдущее сообщение (текст или фото) удаляется,
    отправляется новое сообщение с картинкой.
    """

    try:
        await query.message.delete()
    except Exception:
        pass

    with open(MAIN_PHOTO, "rb") as photo:

        await query.message.chat.send_photo(
            photo=photo,
            caption=caption,
            reply_markup=reply_markup,
        )


async def show_text_menu(query, text, reply_markup):
    """
    Показывает раздел как обычный текст.
    Если предыдущее сообщение было фото (например, только что
    из главного меню) — редактировать текст на нём нельзя,
    поэтому удаляем и шлём новое текстовое сообщение.
    Если предыдущее сообщение уже было текстом — просто редактируем
    (без лишнего пересоздания сообщения, без мигания).
    """

    if query.message.photo:

        try:
            await query.message.delete()
        except Exception:
            pass

        await query.message.chat.send_message(
            text=text,
            reply_markup=reply_markup,
        )

    else:

        await query.edit_message_text(
            text=text,
            reply_markup=reply_markup,
        )


async def button_handler(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
):

    query = update.callback_query

    await query.answer()

    action = query.data

    #
    # Menu
    #

    if action == "main":

        await show_photo_menu(
            query,
            caption=WELCOME_TEXT,
            reply_markup=main_menu(),
        )

        return

    #
    # Servnik
    #

    if action == "server":

        await show_text_menu(
            query,
            text=get_server_status(),
            reply_markup=server_menu(),
        )

        return

    #
    # Docker
    #

    if action == "docker":

        containers = get_containers()

        await show_text_menu(
            query,
            text=docker_overview(),
            reply_markup=docker_menu(containers),
        )

        return

    #
    # Container
    #

    if action.startswith("container:"):

        container = action.replace("container:", "")

        await show_text_menu(
            query,
            text=get_container_info(container),
            reply_markup=container_menu(container),
        )

        return