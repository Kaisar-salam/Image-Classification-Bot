import telebot
from config import API_TOKEN
from logic_ai import get_class

bot= telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(message.chat.id, "hello. i am Kaisar's bot")

@bot.message_handler(content_types=['photo'])
def get_photo(message):
    file_info=bot.get_file(message.photo[-1].file_id)
    file_name = file_info.file_path.split('/')[-1]
    downloaded_file = bot.download_file(file_info.file_path)
    with open("images/"+file_name, 'wb') as new_file:
        new_file.write(downloaded_file)
    #bot.send_chat_action(message.chat.id, 'typing')
    bot.send_message(message.chat.id, "Происходит определение животного для дальнейших работ")
    class_name, score = get_class("images/"+file_name)
    if class_name=="рысь":
        bot.reply_to(message, "Это рысь,  очень опастное животное, остерегайтесь его")
    elif class_name=="сайгак":
        bot.reply_to(message, " Это сайгак, очень быстрое животное, он любопытный")
    elif class_name=="кракодил":
        bot.reply_to(message, " Это кракодил, очень страшное животное, он любит кушать мясо")
    else:
        bot.reply_to(message, "Нам пока не знакомо это животное")
    

bot.polling()

