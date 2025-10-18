pip install pyTelegramBotAPI
token = "8280310885:AAG3A0ipOAc638dNj1iEN3O9giX_Wsrj5K4"
import telebot
import random
import os
import json
from telebot import types

bot = telebot.TeleBot(token)


@bot.message_handler(content_types=['photo'])
def photo(message):   
     fileID = message.photo[-1].file_id   
     file_info = bot.get_file(fileID)
     downloaded_file = bot.download_file(file_info.file_path)
     with open("image.jpg", 'wb') as new_file:
         new_file.write(downloaded_file)
     bot.send_photo(message.chat.id, downloaded_file)

@bot.message_handler(commands=['registration']) 
def Command_registration_step_one(message):
    bot.send_message(message.chat.id, "Давайте приступим", reply_markup=telebot.types.ReplyKeyboardRemove())
    markup = telebot.types.InlineKeyboardMarkup()
    button_sign_in = telebot.types.InlineKeyboardButton("Войти", callback_data='signin')
    button_registration = telebot.types.InlineKeyboardButton("Зарегистрироваться", callback_data='register')
    markup.add(button_sign_in, button_registration)
    bot.send_message(message.chat.id, "Вы хотите зарегистрироваться или войти?", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data in ['signin', 'register']) 
def Command_registration_step_two(call):
    if call.data == 'signin':
        bot.send_message(call.message.chat.id, "Введите свой логин для входа:")
        bot.register_next_step_handler(call.message, process_entering, mode='signin')
    elif call.data == 'register':
        bot.send_message(call.message.chat.id, "Введите логин для регистрации:")
        bot.register_next_step_handler(call.message, process_entering, mode='register')

def process_entering(message, mode): 
    login = message.text
    with open('Users.json', 'r', encoding='utf-8') as users_file:
        users_data = json.load(users_file)
        if mode == 'signin':
            if login in users_data:
                if users_data[login] == message.chat.id:
                    bot.send_message(message.chat.id, f"Вы вошли в аккаунт.")
            else:
                bot.send_message(message.chat.id, f"вы ввели неправильный логин,попробуйте снова.")
        else:
            if login in users_data:
                bot.send_message(message.chat.id, f"Такой логин уже существует, попробуйте снова.")
            else:
                users_data[login] = message.chat.id
                with open('Users.json', 'w', encoding='utf-8') as users_file:
                    json.dump(users_data, users_file, ensure_ascii=False, indent=4)
                bot.send_message(message.chat.id, f"Регистрация завершена.\nВаш логин: {login}")

@bot.message_handler(content_types=["text"])
def repeat_all_messages(message):
    if message.text == "/help":
        bot.send_message(message.chat.id, "Если прислать текст,бот ответит перевернутым текстом.Если прислать фото,бот ответит тем же самым фото")
    elif message.text == "/testcommand":
        bot.send_message(message.chat.id, "Создатель программы - Денис Александров")
    elif message.text == "/start":
        bot.send_message(message.chat.id, "Бот запущен,пришлите текст,фото или зарегестрируйтесь")
    else:
        bot.send_message(message.chat.id, ''.join(reversed(message.text)))


if __name__ == '__main__':
     bot.infinity_polling()
