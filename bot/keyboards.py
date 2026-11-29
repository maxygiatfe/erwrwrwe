from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo

from .config import WEBAPP_URL
from .db import PLANS


def btn(text, *, cb=None, style=None, url=None, web_app=None) -> InlineKeyboardButton:
    """style: 'primary' | 'success' | 'danger' (цветные кнопки Bot API)."""
    extra = {"style": style} if style else {}
    return InlineKeyboardButton(text=text, callback_data=cb, url=url, web_app=web_app, **extra)


def kb(rows) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=rows)


def start_kb():
    return kb([
        [btn("🍏 Установить бот на IOS", cb="start:ios", style="success")],
        [btn("🤖 Установить бот на Android", cb="start:android", style="success")],
        [btn("❓ Как подключить?", cb="start:how", style="primary")],
        [btn("🙂 Премиум", cb="premium:start")],
    ])


def back_start_kb():
    return kb([[btn("⬅️ Назад", cb="start:back", style="danger")]])


def guide_kb():
    return kb([
        [btn("Подключить", url="tg://settings/edit", style="success")],
        [btn("⬅️ Назад", cb="start:back", style="danger")],
    ])


def main_kb(u):
    chats = (
        btn("🔎 Мои чаты", web_app=WebAppInfo(url=WEBAPP_URL), style="primary")
        if WEBAPP_URL
        else btn("🔎 Мои чаты", cb="chats", style="primary")
    )

    def toggle(label, flag, data):
        return btn(f"{'🟢' if flag else '🔴'} {label}", cb=data, style="success" if flag else "danger")

    return kb([
        [chats],
        [btn("ℹ️ Мой профиль", cb="menu:profile"), btn("🇷🇺 Язык", cb="menu:lang")],
        [toggle("Удаления", u.notify_deleted, "toggle:deleted"), toggle("Изменения", u.notify_edited, "toggle:edited")],
        [btn("💬 Автоответчик", cb="soon:autoreply", style="danger"), btn("🆔 Мой статус", cb="soon:status", style="danger")],
        [btn("📋 Все команды (мут и др...)", cb="soon:commands")],
        [btn("⚠️ Мои важные", cb="soon:important"), btn("🏆 Достижения", cb="soon:achievements")],
        [btn("🙂 Тот самый Премиум", cb="premium:menu", style="success")],
    ])


def back_menu_kb():
    return kb([[btn("⬅️ Назад", cb="menu:main", style="danger")]])


def premium_kb(origin: str):
    rows = [
        [btn(f"⭐ {title} — {stars}", cb=f"buy:{code}", style="primary")]
        for code, (title, _days, stars) in PLANS.items()
    ]
    rows.append([btn("🎟 Промокод", cb="promo")])
    back = "start:back" if origin == "start" else "menu:main"
    rows.append([btn("⬅️ Назад", cb=back, style="danger")])
    return kb(rows)
