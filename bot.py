import os
from pyrogram import Client, filters
from pyrogram.types import Message

# جلب البيانات من متغيرات البيئة تلقائياً
API_ID = int(os.environ.get("API_ID", "35878591"))
API_HASH = os.environ.get("API_HASH", "9d4a5ec3157811b656404fe50e0e96")
BOT_TOKEN = os.environ.get("BOT_TOKEN", "8428982733:AAGOuTZsJhUnozD-VzE7Yj9Uu2PW_yT4Tuc")
CHANNEL_ID = int(os.environ.get("CHANNEL_ID", "-1002220456247"))

app = Client("cima_bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

@app.on_message(filters.command("start"))
async def start_cmd(client, message: Message):
    await message.reply_text("أهلاً بك في بوت سيما بالليل! أرسل لي أي فيديو في القناة لأعطيك رابط تشغيله مباشرة على جوجل كروم.")

@app.on_message(filters.channel & (filters.video | filters.document))
async def handle_channel_video(client, message: Message):
    bot_user = (await client.get_me()).username
    stream_link = f"https://t.me/{bot_user}?start=video_{message.id}"
    
    await client.send_message(
        chat_id=CHANNEL_ID,
        text=f"🎬 **تم توليد رابط المشاهدة بنجاح!**\n\n🔗 رابط المتصفح: {stream_link}",
        reply_to_message_id=message.id
    )

if __name__ == "__main__":
    app.run()