from logic import detect
import telebot

print(detect("images/1.jpg"))
# Токен
bot = telebot.TeleBot("7728263391:AAE2aextJi3yYpY1gpnxL302mV8-wiADNwU")

# Команда /start
@bot.message_handler(commands=['start'])
def send_start(message):
    bot.reply_to(message, "Привет! Я твой Telegram бот. Напиши /help если хочешь ознакомится с командами")

@bot.message_handler(content_types=['photo'])
def handle_docs_photo(message):

    
    file_info = bot.get_file(message.photo[-1].file_id)
    file_name = file_info.file_path.split('/')[-1] 

    downloaded_file = bot.download_file(file_info.file_path)
    with open(file_name, 'wb') as new_file:
        new_file.write(downloaded_file) 

@bot.message_handler(content_types=['text'])
def handle_non_photo(message):
    bot.send_message(message.chat.id, "Вы забыли загрузить картинку.")



bot.polling()
print(detect("C:Users\Admin\Desktop\aibot\download.jpg"))