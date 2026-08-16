import os
import html
from telegram import (
    Bot,
    Update,
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)
from telegram.ext import (
    ApplicationBuilder,
    ContextTypes,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    filters,
)

# ================== КОНФИГУРАТСИЯ ==================
BOT_TOKEN = "8901212419:AAEFbRcejV08IoRUA8av4q0jbW2CR8ddKfI"
ADMIN_CHAT_ID =   "8107070210"        # айди чати админ (рақам, на матн)
ADMIN_USERNAME = "@zudbor_magazin"  # username-и админ барои тамос бо мизоҷ

CARD_BANK = "Dushanbe City"
CARD_NUMBER = "004449980"

INSTAGRAM_URL = "https://www.instagram.com/citybor?igsh=MTVveHV2Zms5cXBzMg=="

# ================== МАҲСУЛОТҲО ==================
# Ҳар маҳсулот рақами ХОСИ худро дорад (мисоли шумо: 33). Рақамҳо фарқ надоранд,
# фақат бояд БЕТАКРОР бошанд, то мизоҷ бо рақам маҳсулотро интихоб кунад.
PRODUCTS = {
    33: {"name": "мачмуи машкхои даст", "price": 100, "emoji": "💪"},
    34: {"name": "ps 4 чостик", "price": 170, "emoji": "🎮"},
    35: {"name": "комплект барои отжимани барои грижа барои даст", "price": 120, "emoji": "🏋️‍♂️"},
    36: {"name": "тригер напалчки", "price": 80, "emoji": "🎯"},
    37: {"name": "кути обнушак", "price": 50, "emoji": "🥤"},
}

# ================== ХОТИРАИ МУВАҚҚАТӢ ==================
# user_data[chat_id] = {"pending_product": int|None, "awaiting_receipt": bool}
user_data = {}


def get_user(chat_id):
    return user_data.setdefault(chat_id, {"pending_product": None, "awaiting_receipt": False})


# ================== МЕНЮ ==================
def main_menu_keyboard():
    return ReplyKeyboardMarkup(
        [
            [KeyboardButton("🛍 Маҳсулотҳо")],
            [KeyboardButton("🆕 Маҳсулоти нав")],
            [KeyboardButton("📸 Instagram")],
        ],
        resize_keyboard=True,
    )


def products_text():
    lines = ["🛍 <b>Маҳсулотҳои мо:</b>\n"]
    for num, item in PRODUCTS.items():
        name = html.escape(item["name"])
        lines.append(f"{item['emoji']} <b>№{num}</b> — {name} — <b>{item['price']} сомонӣ</b>")
    lines.append("\n✍️ Барои харидан, рақами маҳсулотро нависед (мисол: 33).")
    return "\n".join(lines)


# ================== ҲАНДЛЕРҲО ==================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    get_user(chat_id)
    await context.bot.send_message(
        chat_id=chat_id,
        text="👋 Хуш омадед ба <b>интернет-магазини мо</b>!\n\nАз менюи поён истифода баред 👇",
        parse_mode="HTML",
        reply_markup=main_menu_keyboard(),
    )


async def whoami(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"Chat ID: {update.effective_chat.id}")


async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "ℹ️ /start — оғоз.\n🛍 Маҳсулотҳо — рӯйхати молҳо.\nБарои харид рақами молро нависед."
    )


async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    text = update.message.text.strip()
    data = get_user(chat_id)

    # --- Менюи Маҳсулотҳо ---
    if text == "🛍 Маҳсулотҳо":
        await update.message.reply_text(products_text(), parse_mode="HTML")
        return

    # --- Менюи Маҳсулоти нав ---
    if text == "🆕 Маҳсулоти нав":
        await update.message.reply_text(
            "🙏 Ҳоло чизи нав наомадааст. Ҳамин ки маҳсулоти нав омад, ба шумо хабар медиҳам."
        )
        return

    # --- Менюи Instagram ---
    if text == "📸 Instagram":
        await update.message.reply_text(
            f"📸 Саҳифаи Instagram-и мо:\n\n{INSTAGRAM_URL}"
        )
        return

    # --- Мизоҷ рақами маҳсулотро навишт ---
    if text.isdigit():
        num = int(text)
        if num in PRODUCTS:
            item = PRODUCTS[num]
            name = html.escape(item["name"])
            data["pending_product"] = num
            data["awaiting_receipt"] = True
            await update.message.reply_text(
                f"✅ Шумо интихоб кардед: {item['emoji']} <b>{name}</b>\n"
                f"💰 Нарх: <b>{item['price']} сомонӣ</b>\n\n"
                f"💳 Барои харидан, лутфан маблағро ба корти зерин гузаронед:\n"
                f"<b>{CARD_BANK}</b>: <code>{CARD_NUMBER}</code>\n\n"
                f"📸 Баъд аз пардохт, сурати чекро ба ҳамин ҷо фиристед.",
                parse_mode="HTML",
            )
        else:
            await update.message.reply_text(
                "❗ Чунин рақами маҳсулот нест. Барои дидани рӯйхат «🛍 Маҳсулотҳо»-ро зер кунед."
            )
        return

    # --- Ягон чизи дигар ---
    await update.message.reply_text(
        "❓ Нафаҳмидам. Лутфан аз менюи поён истифода баред ё рақами маҳсулотро нависед.",
        reply_markup=main_menu_keyboard(),
    )


async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    data = get_user(chat_id)

    if not (data.get("awaiting_receipt") and data.get("pending_product") is not None):
        await update.message.reply_text(
            "❗ Аввал маҳсулотро аз рӯйхат интихоб кунед (рақамашро нависед), баъд чекро фиристед."
        )
        return

    num = data["pending_product"]
    item = PRODUCTS[num]
    user = update.effective_user
    photo_file_id = update.message.photo[-1].file_id

    full_name = html.escape(user.full_name or "—")
    username = html.escape(user.username) if user.username else "—"
    item_name = html.escape(item["name"])

    caption = (
        f"🧾 <b>Чеки нав!</b>\n"
        f"👤 Мизоҷ: {full_name}\n"
        f"🆔 Username: @{username}\n"
        f"🆔 Chat ID: <code>{chat_id}</code>\n"
        f"🛍 Маҳсулот: {item['emoji']} {item_name} (№{num})\n"
        f"💰 Нарх: {item['price']} сомонӣ"
    )
    keyboard = InlineKeyboardMarkup(
        [[
            InlineKeyboardButton("✅ Бале", callback_data=f"yes:{chat_id}:{num}"),
            InlineKeyboardButton("❌ Не", callback_data=f"no:{chat_id}:{num}"),
        ]]
    )

    try:
        await context.bot.send_photo(
            chat_id=ADMIN_CHAT_ID,
            photo=photo_file_id,
            caption=caption,
            parse_mode="HTML",
            reply_markup=keyboard,
        )
    except Exception as e:
        await update.message.reply_text(f"⚠️ Хатогӣ дар ирсоли чек ба админ: {e}")
        return

    data["awaiting_receipt"] = False
    data["pending_product"] = None

    await update.message.reply_text("⏳ Лутфан каме интизор бошед, чекатон санҷида истодааст.")


async def callback_query_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    try:
        action, target_chat_id_str, num_str = query.data.split(":")
        target_chat_id = int(target_chat_id_str)
        num = int(num_str)
    except (ValueError, AttributeError):
        return

    item = PRODUCTS.get(num)
    item_name = html.escape(item["name"]) if item else "маҳсулот"

    if action == "yes":
        text = (
            "🎉 <b>Табрик! Шумо ин маҳсулотро харидед!</b>\n\n"
            "📦 Барои гирифтани фармоиш, лутфан ба админ инҳоро нависед:\n"
            "👤 Ному насаб\n"
            "📱 Рақами телефон\n"
            "📍 Суроғаи аниқ\n\n"
            f"Админ: {ADMIN_USERNAME}"
        )
        status_line = "\n\n✅ ТАСДИҚ ШУД"
    else:
        text = (
            f"❌ Мутаассифона, чеки шумо барои «{item_name}» тасдиқ нашуд.\n"
            f"Лутфан бо админ тамос гиред: {ADMIN_USERNAME}"
        )
        status_line = "\n\n❌ РАД ШУД"

    try:
        await context.bot.send_message(chat_id=target_chat_id, text=text, parse_mode="HTML")
    except Exception:
        pass

    try:
        old_caption = query.message.caption_html or query.message.caption or ""
        await query.edit_message_caption(caption=old_caption + status_line, parse_mode="HTML")
    except Exception:
        pass


def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(CommandHandler("whoami", whoami))
    app.add_handler(CallbackQueryHandler(callback_query_handler))
    app.add_handler(MessageHandler(filters.PHOTO, handle_photo))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_text))

    print("Bot started...")
    app.run_polling()


if __name__ == "__main__":
    main()