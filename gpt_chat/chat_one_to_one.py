import g4f
import json
import time


user_histories_1 = []
user_histories_2 = []

# message_1 = 'давай представим, что ты начальник а я программист. Тебе надо сделать django проект на пайтон. Его суть: сайт по аналогии с codewars. Только очень простой. Доступ' \
# 'к задачам организован через api' \
# 'уже готова база данных и доступ к ней через api на fastapi. ' \
# 'на сайте можно выбирать задачи и решить их, должен быть встроенный интерпретатор'\
# 'Ты описываешь мне его характеристики, а я задаю тебе вопросы и уточнения по реализации. нам нужно разработать Т3 на программу. Наш диалог будет в виде чата. ' \
# 'Ты просто отвечаешь и если все устраивает,  то переходим к следующему шагу. Лишнего от себя ничего не пиши. ' \
# 'Когда тебя все устроит, напиши сообщение "меня все устраивает, делаем"'

# message_2 = 'Давай представим,что ты программист, а я начальник. Я даю тебе задание, а ты узнаешь у меня детали по реализации. ' \
# 'Сейчас нам надо разработать ТЗ. Лишнего от себя ничего не пиши. Когда все моменты будут прояснены для тебя, ты напишеш итоговый вариант ТЗ '

# print(message)
# user_histories.append({"role": "user", "content": message})

# response = g4f.ChatCompletion.create(
# model="gpt-4",
# messages=user_histories
# )

# print(response)
# messages = json.loads(response.strip("'''json"))
# print(message)
message_1 ='давай представим, что ты начальник а я ученый, те надо построить вечный двигатель. Нужно стремиться получить конкретный результат'
message_2 ='Давай представим,что ты ученый, а я начальник. Я даю тебе задание, а ты узнаешь у меня детали по реализации.' \
' Не надо категоричных ответов, в стиле "это не возможно", прояви фантазию. Нужно стремиться получить конкретный результат и предоставить его начальнику'




def chat(message, user_histories):
    time.sleep(1)
    print(message)
    user_histories.append({"role": "user", "content": message})

    response = g4f.ChatCompletion.create(
    model="gpt-4",
    messages=user_histories
    )

    
    # Добавляем ответ бота в историю
    user_histories.append({"role": "assistant", "content": response})
    print()
    # print(response)

    return user_histories

    

user_histories_1 + chat(message_1, user_histories_1)
user_histories_2 + chat(message_2, user_histories_2)

while True:

    user_histories_2 + chat(user_histories_1[-1]["content"], user_histories_2)
    user_histories_1 + chat(user_histories_2[-1]["content"], user_histories_1)
    