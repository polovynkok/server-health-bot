from telegram import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)


def main_menu():

    keyboard = [

        [
            InlineKeyboardButton(
                "🖥 Server",
                callback_data="server",
            ),

            InlineKeyboardButton(
                "🐳 Docker",
                callback_data="docker",
            ),
        ],

    ]

    return InlineKeyboardMarkup(keyboard)


def server_menu():

    keyboard = [

        [
            InlineKeyboardButton(
                "🔄 Refresh",
                callback_data="server",
            ),
        ],

        [
            InlineKeyboardButton(
                "🐳 Docker",
                callback_data="docker",
            ),
        ],

        [
            InlineKeyboardButton(
                "⬅ Main menu",
                callback_data="main",
            )
        ],

    ]

    return InlineKeyboardMarkup(keyboard)


def docker_menu(containers):

    keyboard = []

    for container in containers:

        keyboard.append(
            [
                InlineKeyboardButton(
                    f"📦 {container}",
                    callback_data=f"container:{container}",
                )
            ]
        )

    keyboard.append(
        [
            InlineKeyboardButton(
                "🔄 Refresh",
                callback_data="docker",
            )
        ]
    )

    keyboard.append(
        [
            InlineKeyboardButton(
                "⬅ Main menu",
                callback_data="main",
            )
        ]
    )

    return InlineKeyboardMarkup(keyboard)


def container_menu(container):

    keyboard = [

        [
            InlineKeyboardButton(
                "🔄 Refresh",
                callback_data=f"container:{container}",
            )
        ],

        [
            InlineKeyboardButton(
                "⬅ Docker",
                callback_data="docker",
            )
        ],

    ]

    return InlineKeyboardMarkup(keyboard)