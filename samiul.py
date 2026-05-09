from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

from datetime import datetime, timedelta
import random

# ═══════════════════════════════
#        BOT TOKEN
# ═══════════════════════════════

TOKEN = "8782025205:AAFfnhY1wjAU9lXKIeu6wxb6wdE96129BEw"

# ═══════════════════════════════
#        OTC MARKETS
# ═══════════════════════════════

markets = [
    "𝙾𝚃𝙲 𝚄𝚂𝙳𝙸𝙽𝚁",
    "𝙾𝚃𝙲 𝚄𝚂𝙳𝙱𝚁𝙻",
    "𝙾𝚃𝙲 𝚄𝚂𝙳𝙼𝚇𝙽",
    "𝙾𝚃𝙲 𝚄𝚂𝙳𝙴𝙶𝙿",
    "𝙾𝚃𝙲 𝚄𝚂𝙳𝙿𝙷𝙿",
    "𝙾𝚃𝙲 𝙵𝙱",
    "𝙾𝚃𝙲 𝙼𝙲𝙳",
    "𝙾𝚃𝙲 𝙶𝙾𝙻𝙳"
]

# ═══════════════════════════════
#      MARKET BUTTON MENU
# ═══════════════════════════════

def get_market_buttons():

    keyboard = [
        [
            InlineKeyboardButton(markets[0], callback_data=markets[0]),
            InlineKeyboardButton(markets[1], callback_data=markets[1])
        ],
        [
            InlineKeyboardButton(markets[2], callback_data=markets[2]),
            InlineKeyboardButton(markets[3], callback_data=markets[3])
        ],
        [
            InlineKeyboardButton(markets[4], callback_data=markets[4]),
            InlineKeyboardButton(markets[5], callback_data=markets[5])
        ],
        [
            InlineKeyboardButton(markets[6], callback_data=markets[6]),
            InlineKeyboardButton(markets[7], callback_data=markets[7])
        ]
    ]

    return InlineKeyboardMarkup(keyboard)

# ═══════════════════════════════
#          START COMMAND
# ═══════════════════════════════

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = """
═━═𝚂𝙰𝙼𝙸𝚄𝙻 𝙺𝙾𝙼𝙱𝙸𝙽𝙴𝚁 𝙿𝚁𝙾═━═

📊 𝗦𝗘𝗟𝗘𝗖𝗧 𝗬𝗢𝗨𝗥 𝗢𝗧𝗖 𝗠𝗔𝗥𝗞𝗘𝗧
👇👇👇
"""

    await update.message.reply_text(
        text=text,
        reply_markup=get_market_buttons()
    )

# ═══════════════════════════════
#        SIGNAL GENERATOR
# ═══════════════════════════════

async def signal(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query
    await query.answer()

    market = query.data

    # NEXT MINUTE TIME
    now = datetime.now()
    next_minute = now + timedelta(minutes=1)

    mathTime = next_minute.strftime("%H:%M")
    mathMarket = market

    # RANDOM BUY / SELL
    direction = random.choice(["BUY", "SELL"])

    if direction == "BUY":
        signal_text = "🟢 BUY"
    else:
        signal_text = "🔴 SELL"

    # SIGNAL MESSAGE
    message = f"""
═━═𝚂𝙰𝙼𝙸𝚄𝙻 𝙺𝙾𝙼𝙱𝙸𝙽𝙴𝚁 𝙿𝚁𝙾═━═

┏━━━━━❰ 𝗧✥𝗪✥𝗦 ❱━━━━━┓

📊 <b>PAIR</b>        ➜ {mathMarket}

🕓 <b>TIME</b>        ➜ {mathTime}

⌛️ <b>EXPIRE</b>      ➜ M1

👉🏻 <b>DIRECTION</b> ➜ {signal_text}

┗━━━━━❰ 𝗧✥𝗪✥𝗦 ❱━━━━━┛

🔁 𝗠𝗮𝗿𝗸𝗲𝘁 𝗧𝗿𝗲𝗻𝗱  ➜ 🟡 𝗡𝗘𝗨𝗧𝗥𝗔𝗟

📊 𝗕𝗮𝗰𝗸𝘁𝗲𝘀𝘁𝗲𝗱 ➜ 𝗛𝗶𝗴𝗵 𝗔𝗰𝗰𝘂𝗿𝗮𝗰𝘆

⚠️ 𝗠𝗮𝗿𝗸𝗲𝘁 ➜ 𝗩𝗼𝗹𝗮𝘁𝗶𝗹𝗲

━━━━━━━━━𝗧𝗪𝗦━━━━━━━━━━

📞 𝗦𝗨𝗣𝗣𝗢𝗥𝗧 ➜ @TD_SAMIUL_0
"""

    # SIGNAL SEND
    await query.message.reply_text(
        message,
        parse_mode="HTML"
    )

    # 1 SECOND WAIT
    await context.application.create_task(wait_and_show_menu(query))

# ═══════════════════════════════
#   SHOW MARKET MENU AGAIN
# ═══════════════════════════════

async def wait_and_show_menu(query):

    import asyncio
    await asyncio.sleep(1)

    text = """
═━═𝚂𝙰𝙼𝙸𝚄𝙻 𝙺𝙾𝙼𝙱𝙸𝙽𝙴𝚁 𝙿𝚁𝙾═━═

📊 𝗦𝗘𝗟𝗘𝗖𝗧 𝗬𝗢𝗨𝗥 𝗢𝗧𝗖 𝗠𝗔𝗥𝗞𝗘𝗧
👇👇👇
"""

    await query.message.reply_text(
        text=text,
        reply_markup=get_market_buttons()
    )

# ═══════════════════════════════
#            MAIN
# ═══════════════════════════════

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(signal))

print("BOT RUNNING SUCCESSFULLY...")

app.run_polling()
