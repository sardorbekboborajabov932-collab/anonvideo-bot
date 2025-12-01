import logging
from aiogram import Bot, Dispatcher, executor, types

API_TOKEN = "8433511446:AAF_xL9Jr3mIKVW-s-viM33-ASCK55peUW0"

logging.basicConfig(level=logging.INFO)

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(content_types=['video', 'document'])
async def handle_video(message: types.Message):
    chat_id = message.chat.id

    if message.video:
        file_id = message.video.file_id
        await bot.send_video(chat_id, file_id, caption="🕶 Anonim tarzda yuborildi")
    elif message.document:
        file_id = message.document.file_id
        await bot.send_document(chat_id, file_id, caption="🕶 Anonim tarzda yuborildi")

    try:
        await message.delete()
    except:
        pass

@dp.message_handler()
async def help_message(message: types.Message):
    await message.reply("Menga video yuboring — men uni guruhga ANONIM tarzda qayta yuboraman.")

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
