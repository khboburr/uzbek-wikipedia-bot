# Uzbek Wikipedia Bot

A Telegram bot that finds articles on [Uzbek Wikipedia](https://uz.wikipedia.org). I built it in 2021.

## What it does

Send any topic, for example `Samarqand` or `Amir Temur`. The bot replies with the summary of the matching article and a link to it.

If the topic is ambiguous, the bot lists the possible articles so you can be more specific. Long summaries are split to fit Telegram's 4096-character limit.

## 2026 cleanup

- **Better search:** the bot searches first and then opens the best match. The old version used `wikipedia.page()` with auto-suggest, which often opened the wrong article, and it treated ambiguous topics as "not found".
- **The broadcast buttons were never connected** to a handler, so announcements did nothing.
- **Users are stored in SQLite.** The text files grew with every `/start`, and the user list was lost when the bot restarted.
- **Wikipedia requests run in a background thread,** so one slow search doesn't freeze the bot for everyone.
- **Updated** to python-telegram-bot v22, with the token in a `.env` file.

## Run it yourself

Requires Python 3.10 or newer.

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env               # add your bot token from @BotFather and your Telegram ID
python bot.py
```

Run the tests with `pip install -r requirements-dev.txt` and then `pytest`.

## Admin panel

As the owner (`ADMIN_ID` in `.env`), I get extra buttons in a private chat with the bot:

- **Statistics:** how many users use the bot
- **Show users:** the full list
- **Broadcast:** `rbt <text>` sends a message to everyone. Photos, videos and audio work too, with the captions `rbr`, `rbv` or `rba`. The bot shows a preview first, with **Jo'natish** (send) and **Bekor qilish** (cancel) buttons.

## Author

Bobur Khamzaev · Telegram [@bobur_khamzayev](https://t.me/bobur_khamzayev) · MIT License
