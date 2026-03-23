import telebot
import requests

# Your New API Token from BotFather
TOKEN = '7018827872:AAHy8cFT-rRaUHZdo0NCt-k-STDc7_Cyttc' 
bot = telebot.TeleBot(TOKEN)

# Your Local API Endpoint
API_URL = "http://localhost:8080/api/data"

@bot.message_handler(commands=['start'])
def welcome(message):
    bot.reply_to(message, "Hello! System is Online. Use /status to fetch API data.")

@bot.message_handler(commands=['status'])
def get_status(message):
    try:
        # Fetching data from your Flask API
        response = requests.get(API_URL)
        data = response.json()
        
        # Formatting the report
        report = (
            f"📊 **SYSTEM LIVE REPORT**\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"👤 **Developer:** {data['user_name']}\n"
            f"🛡️ **Project:** {data['project']}\n"
            f"📈 **Total Reports:** {data['total_reports']}\n"
            f"⚡ **Status:** {data['status']}\n"
            f"💻 **VPS Status:** {data['vps_status']}\n"
            f"━━━━━━━━━━━━━━━━━━━━"
        )
        bot.send_message(message.chat.id, report, parse_mode="Markdown")
    except Exception as e:
        bot.reply_to(message, "Error: Local API Server is offline! Run 'main_api.py' first.")

if __name__ == '__main__':
    print("Bot is running... Waiting for commands.")
    bot.polling()
