import os
import telebot
from flask import Flask, request, abort

# ====== ТВОИ КЛЮЧИ ======
TELEGRAM_TOKEN = "9154249761:AAFHJ5cUHtIC7Qyn17LPgqhAHmUuCdFe8g"
# ========================

bot = telebot.TeleBot(TELEGRAM_TOKEN)
app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is working!"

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
    bot.reply_to(message, "Привет! Я на связи.")

@bot.message_handler(func=lambda message: True)
def chat(message):
    bot.reply_to(message, "В раздумьях..")
    # Пока просто отвечаем эхом, чтобы проверить, что Webhook работает
    bot.reply_to(message, f"Ты написал: {message.text}")

if __name__ == "__main__":
    render_url = os.environ.get("RENDER_EXTERNAL_URL")
    if render_url:
        bot.remove_webhook()
        bot.set_webhook(url=f"{render_url}/webhook")
    
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
