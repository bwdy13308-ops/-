import telebot
import yt_dlp
import os

API_TOKEN = '7631102941:AAH89tXz8f7oPj-FkZkG8D9_r8K6mD9mC_k'

bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "هلا عبود! دزلي رابط الفيديو وأني أحمله الك.")

@bot.message_handler(func=lambda message: True)
def download_video(message):
    url = message.text
    if "http" in url:
        bot.reply_to(message, "جاري التحميل...")
        try:
            ydl_opts = {
                'format': 'best',
                'outtmpl': 'video.mp4',
            }
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            
            with open('video.mp4', 'rb') as video:
                bot.send_video(message.chat.id, video)
            
            os.remove('video.mp4')
        except Exception as e:
            bot.reply_to(message, "خطأ بالتحميل.")
    else:
        bot.reply_to(message, "دزلي رابط صحيح.")

bot.polling()
