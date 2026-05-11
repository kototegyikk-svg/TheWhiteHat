import os
import asyncio
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters
import yt_dlp

# @BotFather ဆီကရတဲ့ Token ကို ဒီမှာထည့်ပါ
TOKEN = '8689973556:AAFy2XGPVyfS-E3OkljfU1V5sJ6Cr0QjE_o'

async def download_video(url):
    ydl_opts = {
        'format': 'best',
        'outtmpl': 'downloaded_video.%(ext)s',
        'max_filesize': 50000000, # 50MB ထက်ကျော်ရင် Telegram က ပို့ရခက်တတ်လို့
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        return ydl.prepare_filename(info)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text
    chat_id = update.message.chat_id
    
    await update.message.reply_text("🔎 Processing... ခဏလေးစောင့်ပေးပါဗျာ လုပ်ပေးနေတယ်နော်။")
    
    try:
        file_path = await download_video(url)
        
        # Video ကို ပြန်ပို့ပေးခြင်း
        with open(file_path, 'rb') as video:
            await context.bot.send_video(chat_id=chat_id, video=video, caption="✅ Downloaded by the Jerry's bot")
        
        # ပို့ပြီးရင် ဖိုင်ကို ပြန်ဖျက်လိုက်ခြင်း
        os.remove(file_path)
        
    except Exception as e:
        await update.message.reply_text(f"❌ Error: {str(e)}")

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message))
    
    print("Bot is running...")
    app.run_polling()