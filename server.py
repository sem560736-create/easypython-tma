#!/usr/bin/env python3
"""Единый сервер EasyPython: Mini App (FastAPI) + Telegram-бот (webhook).

На хостинге (Render) достаточно ОДНОГО сервиса:
  uvicorn server:app --host 0.0.0.0 --port $PORT

Вся маршрутизация Mini App, а также webhook бота и хуки старта/остановки
уже подключены внутри `app.main` (через bot_webhook.mount). Здесь мы только
загружаем переменные окружения и переиспользуем это приложение — чтобы не
создавать второй экземпляр Telegram-бота и не дублировать маршрут /webhook.
"""

import os

from dotenv import load_dotenv
# Важно: .env загружается ДО импорта приложения, т.к. bot_webhook читает
# BOT_TOKEN и WEB_APP_URL в момент импорта.
load_dotenv()

from app.main import app  # noqa: E402,F401  (приложение со всеми маршрутами + webhook)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("PORT", 8000)))
