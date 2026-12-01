import os
import threading
from flask import Flask
import telebot
from openai import OpenAI

# ====== ВСТАВЬ СВОИ КЛЮЧИ СЮДА ======
TELEGRAM_TOKEN = "9154249761:AAFHJjScUHtIC7Qynl7LPgqhAhmUuCdFe8g"
# Ниже твой ключ из Cloud.ru
CLOUD_API_KEY = "ZWZlZmQ2MzctNGE2OC00YTUyLTk1MjctYzE4Y2JkNDFiMzA2.9146bcfe3c05ab5c12a49a60c8e52c32"
# ====================================

bot = telebot.TeleBot(TELEGRAM_TOKEN)

# Подключаемся к Cloud.ru через библиотеку OpenAI
client = OpenAI(
    api_key=CLOUD_API_KEY,
    base_url="https://foundation-models.api.cloud.ru/v1" # Адрес серверов Cloud.ru
)

app = Flask(__name__)

@app.route('/')
def home():
    return "Бот работает, наверное!"

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Привет, спроси меня о чём-нибудь.")

@bot.message_handler(func=lambda message: True)
def chat(message):
    bot.reply_to(message, "В раздумьях..")
    try:
        # Отправляем запрос к GigaChat через Cloud.ru
        response = client.chat.completions.create(
            model="ai-sage/GigaChat3-10B-A1.8B", # Название модели на Cloud.ru
            messages=[
                {"role": "user", "content": message.text}
            ]
        )
        answer = response.choices[0].message.content
        bot.reply_to(message, answer)
    except Exception as e:
        print(f"Ошибка: {e}") # Это поможет нам увидеть ошибку в логах Render
        bot.reply_to(message, "Ошибка, я хз, что ты от меня хочешь,попробуй ещё раз.")

def run_bot():
    bot.infinity_polling()

if __name__ == "__main__":
    threading.Thread(target=run_bot, daemon=True).start()
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
