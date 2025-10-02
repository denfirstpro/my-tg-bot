pip install pyTelegramBotAPI
token = "secret"
import telebot

bot = telebot.TeleBot(token)

@bot.message_handler(content_types=["text"])
def repeat_all_messages(message):
    if message.text == "/help":
        bot.send_message(message.chat.id, "Если прислать текст,бот ответит перевернутым текстом.Если прислать фото,бот ответит тем же самым фото")
    elif message.text == "/testcommand":
        bot.send_message(message.chat.id, "Создатель программы - Денис Александров")
    elif message.text == "/start":
        bot.send_message(message.chat.id, "Бот запущен,пришлите текст или фото")
    else:
        bot.send_message(message.chat.id, ''.join(reversed(message.text)))
@bot.message_handler(content_types=['photo'])
def photo(message):   
     fileID = message.photo[-1].file_id   
     file_info = bot.get_file(fileID)
     downloaded_file = bot.download_file(file_info.file_path)
     with open("image.jpg", 'wb') as new_file:
         new_file.write(downloaded_file)
     bot.send_photo(message.chat.id, downloaded_file)

if __name__ == '__main__':
     bot.infinity_polling()
