import os
import telebot
from flask import Flask, request, abort
from gigachat import GigaChat

# ====== ТВОИ КЛЮЧИ ======
TELEGRAM_TOKEN = "9154249761:AAFHJ5cUHtIC7Qyn17LPgqhAHmUuCdFe8g"
GIGACHAT_KEY = "ZWZlZmQ2MzctNGE2OC00YTUyLTk1MjctYzE4Y2JkNDFiMzA2.9146bcfe3c05ab5c12a49a60c8e52c32"
# ========================

bot = telebot.TeleBot(TELEGRAM_TOKEN)
giga = GigaChat(credentials=GIGACHAT_KEY, verify_ssl_certs=False)
app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is working!"

# Сюда Telegram будет присылать сообщения
@app.route('/webhook', methods=['POST'])
def webhook():
    if request.headers.get('content-type') == 'application/json':
        json_string = request.get_data().decode('utf-8')
        update = telebot.types.Update.de_json(json_string)
        bot.process_new_updates([update])
        return ''
    else:
        abort(403)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Привет! Я на связи. Задавай свой вопрос.")

@bot.message_handler(func=lambda message: True)
def chat(message):
    # Вот тут заменили текст
    bot.reply_to(message, "В раздумьях..")
    
    try:
        response = giga.chat(message.text)
        answer = response.choices[0].message.content
        bot.reply_to(message, answer)
    except Exception as e:
        print(f"Ошибка: {e}")
        # И тут немного поменяли текст ошибки
        bot.reply_to(message, "Что-то пошло не так. Попробуй переформулировать вопрос.")

if __name__ == "__main__":
    # При запуске на Render автоматически ставим вебхук
    render_url = os.environ.get("RENDER_EXTERNAL_URL")
    if render_url:
        bot.remove_webhook()
        bot.set_webhook(url=f"{render_url}/webhook")
    
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
