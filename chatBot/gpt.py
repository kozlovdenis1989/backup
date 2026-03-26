import g4f
import telebot  
import threading
import time 
import random
from toke import TOKEN







bot = telebot.TeleBot(TOKEN)

# Храним историю диалогов
user_histories = {}

# Список случайных сообщений для задержки
thinking_messages = [
    "Я думаю...", "Дай мне пару секунд...", "Чуть погоди...",
    "Суммирую ответ...", "Собираю мысли...", "Думаю над лучшим ответом...",
    "Один момент...", "Скоро отвечу...", "Перевожу с машинного...",
    "Обрабатываю запрос...", "Размышляю над твоим вопросом..."
]

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я бот, использующий GPT-4. Просто задай мне вопрос!")
    user_histories[message.chat.id] = []  # Создаем историю для нового пользователя

@bot.message_handler(commands=['reset'])
def reset_history(message):
    user_id = message.chat.id
    user_histories[user_id] = []  # Очищаем историю
    bot.reply_to(message, "История диалога очищена!")

def send_thinking_message(user_id):
    """Отправляет случайное "думающее" сообщение через 1.5 секунды."""
    time.sleep(1.5)
    thinking_message = random.choice(thinking_messages)
    bot.send_message(user_id, thinking_message)

def generate_response(user_id, message_text):
    """Формирует ответ GPT-4 и отправляет его пользователю."""
    # Добавляем сообщение пользователя в историю
    user_histories[user_id].append({"role": "user", "content": message_text})

    # Отправляем весь контекст в GPT-4
    
    response = g4f.ChatCompletion.create(
        model="gpt-4",
        messages=user_histories[user_id]
    )

    # Добавляем ответ бота в историю
    user_histories[user_id].append({"role": "assistant", "content": response})




     # Разделяем сообщение, если оно длинное
    message_parts = split_message(response)

    # Отправляем все части по очереди
    for part in message_parts:
        bot.send_message(user_id, part)

    # # Отправляем ответ пользователю
    # bot.send_message(user_id, response)





def split_message(message_text):
    """Разделяет длинные сообщения на части, если их длина превышает 4000 символов."""
    max_length = 4000
    return [message_text[i:i + max_length] for i in range(0, len(message_text), max_length)]






@bot.message_handler(func=lambda message: True)
def chatgpt_response(message):
    user_id = message.chat.id

    if user_id not in user_histories:
        user_histories[user_id] = []  # Создаем историю, если её нет

    # Запускаем поток для "думающего" сообщения (через 0.5 сек)
    thinking_thread = threading.Thread(target=send_thinking_message, args=(user_id,))
    thinking_thread.start()

    # Запускаем генерацию ответа в отдельном потоке
    response_thread = threading.Thread(target=generate_response, args=(user_id, message.text))
    response_thread.start()

# Запуск бота
if __name__ == "__main__":
    bot.polling(none_stop=True)




