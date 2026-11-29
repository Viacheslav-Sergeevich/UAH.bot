import telebot
from telebot import types
import random
import string
import requests  # Библиотека для запросов к API
TOKEN = "YOUR_TOKEN_HERE"
bot = telebot.TeleBot(TOKEN)

# 1. Функция генерации пароля
def generate_password(length=12):
	characters = string.ascii_letters + string.digits + "!@#$%"
	return "".join(random.choice(characters) for _ in range(length))
	
# 2. Функция получения курса валют через API
def get_currency_rates():
	   url = "https://open.er-api.com/v6/latest/USD"
	   try:
	   	response = requests.get(url, timeout=5)
	   	response.raise_for_status()
	   	data = response.json()  
	   	# Превращаем ответ сервера в словарь Python
	   	
	   	rates = data["rates"]
	   	eur = data["rates"]["EUR"]
	   	rub = data["rates"]["RUB"]
	   	# Считаем курс евро к рублю через доллар
	   	eur_to_rub = rub / eur
	   	
	   	return (
	   	f"📊 **Актуальный курс валют:**\n\n"
	   	f"🇺🇸 1 USD = {uah:.2f} UAH\n"
	   	f"🇪🇺 1 EUR = {eur_to_uah:.2f} UAH\n"
	   	f"🇪🇺 1 USD = {eur:.2f} EUR"
	   	)
	   except Exception as e:
	   	return f"⚠️ Не удалось получить курс валют. Попробуйте позже."
# 3. Клавиатура с 4 кнопками
def main_keyboard():
	markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
	btn1 = types.KeyboardButton("🔐 Простой (8)")
	btn2 = types.KeyboardButton("🛡 Надёжный (12)")
	btn3 = types.KeyboardButton("🔥 Супер (16)")
	btn4 = types.KeyboardButton("💱 Курс валют")
	markup.add(btn1, btn2, btn3)
	markup.add(btn4)  # Кнопка курса валют будет широкой на новой строке
	return markup
	
@bot.message_handler(commands=["start"])
def send_welcome(message):
	bot.send_message(
	message.chat.id,
	"Привет! Выбери действие на кнопках ниже 👇",
	reply_markup=main_keyboard()
)
@bot.message_handler(func=lambda message: True)
def handle_buttons(message):
	if "Простой" in message.text:
		pwd = generate_password(8)
		bot.send_message(message.chat.id, f"Твой пароль:\n{pwd}", parse_mode="Markdown")
	elif "Надёжный" in message.text:
			pwd = generate_password(12)
			bot.send_message(message.chat.id, f"Твой пароль:\n{pwd}", parse_mode="Markdown")
	elif "Супер" in message.text:
	   	pwd = generate_password(16)
	   	bot.send_message(message.chat.id, f"Твой пароль:\n{pwd}", parse_mode="Markdown")
	elif "Курс валют" in message.text:
		bot.send_message(message.chat.id, "⏳ Загружаю свежие курсы...")
		rates_text = get_currency_rates()
		bot.send_message(message.chat.id, rates_text, parse_mode="Markdown")
	else:
		bot.send_message(message.chat.id, "Нажми на одну из кнопок ниже 👇", reply_markup=main_keyboard())
		
print("Бот с API запущен!")
bot.infinity_polling(timeout=10, long_polling_timeout=5)
