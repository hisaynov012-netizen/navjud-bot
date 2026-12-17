import os, requests
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = "9185407318:AAEUoJaY1UdUi7l8yJ4j56hxRZ-H-ofJXxQ"
ADMIN_ID = 6944430363

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Салом! 👋\n\nUsername-ро фирист, ман месанҷам дар Telegram / Instagram / TikTok мавҷуд аст ё озод.\n\nМисол: abubakr")

def check(url):
    try:
        r = requests.get(url, timeout=8, headers={"User-Agent":"Mozilla/5.0"})
        if r.status_code == 404:
            return "🟢 ОЗОД"
        elif r.status_code == 200:
            return "🔴 МАВҶУД"
        else:
            return f"❓ Номаълум ({r.status_code})"
    except:
        return "❓ Хатогӣ"

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    u = update.message.text.strip().lstrip("@").split()[0]
    if len(u) < 3:
        await update.message.reply_text("Username бояд аз 3 ҳарф зиёд бошад.")
        return
    await update.message.reply_text(f"Санҷида истодаам: @{u} ...")
    tg = check(f"https://t.me/{u}")
    ig = check(f"https://www.instagram.com/{u}/")
    tt = check(f"https://www.tiktok.com/@{u}")
    await update.message.reply_text(f"Натиҷа барои @{u}:\n\nTelegram: {tg}\nInstagram: {ig}\nTikTok: {tt}\n\nБоз як username фирист 👇")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle))
    print("Bot started")
    app.run_polling()

if __name__ == "__main__":
    main()
