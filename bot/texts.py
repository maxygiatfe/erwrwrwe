START = "Сделаем это?"

GUIDE = (
    "<b>Как подключить бота</b>\n\n"
    "1. Профиль → «Изм.»\n"
    "2. «Автоматизация чатов»\n"
    "3. Найдите <b>LoggySave</b> и нажмите «Добавить»\n"
    "4. Включите все разрешения в разделе «Сообщения»"
)

PREMIUM = (
    "🙂 <b>PREMIUM</b>\n\n"
    "<b>После покупки вам станет доступно:</b>\n\n"
    "<blockquote>— 💬 Сохранение ваших чатов\n"
    "— 🔔 Уведомления об удалениях или изм. сообщений\n"
    "— 🛡 Антимут, спам, троллинг\n"
    "— 🤖 Умный ИИ автоответчик\n"
    "— ✨ ИИ функции в чатах\n"
    "— 📌 Telegram статус\n"
    "— 🎞 Эксклюзивные premium-анимации\n"
    "— 🚫 Никакой рекламы и обязательных подписок</blockquote>"
)

CONNECTED = "Бот успешно подключён 🍀\n\nУправление ботом:"
DISCONNECTED = "Бот отключён. Чтобы подключить снова, откройте «Автоматизация чатов» в настройках Telegram."
MAIN = "Управление ботом:"

RIGHTS = [
    ("can_reply", "отвечать"),
    ("can_read_messages", "отмечать прочитанным"),
    ("can_delete_sent_messages", "удалять свои"),
    ("can_delete_all_messages", "удалять любые"),
    ("can_edit_name", "менять имя"),
]


def profile(u) -> str:
    uname = f"@{u.username}" if u.username else "—"
    conn = "Подключение активно" if u.connected else "Подключение не активно"
    lines = "\n".join(f"{'🟢' if u.rights.get(k) else '🔴'} {label}" for k, label in RIGHTS)
    return (
        "<b>Мой профиль</b>\n\n"
        f"<blockquote>Имя {u.first_name}\n"
        f"Юзернейм {uname}\n"
        f"ID <code>{u.id}</code>\n"
        f"{u.premium_label}\n"
        f"{conn}</blockquote>\n\n"
        f"<b>Доступ, который вы выдали боту в настройках:</b>\n{lines}"
    )
