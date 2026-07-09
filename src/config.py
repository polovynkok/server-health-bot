from pathlib import Path
from dotenv import load_dotenv
import os

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise RuntimeError(
        "BOT_TOKEN не найден. Проверь, что в корне проекта "
        f"лежит файл .env (ожидаемый путь: {BASE_DIR / '.env'}) "
        "и что в нём есть строка BOT_TOKEN=твой_токен"
    )