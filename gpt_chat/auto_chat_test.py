import time
import g4f
import os

# Пути к файлам
CMD_FILE = 'commands.txt'
RESP_FILE = 'response.txt'

def read_command():
    if os.path.exists(CMD_FILE):
        with open(CMD_FILE, 'r', encoding='utf-8') as f:
            cmd = f.read().strip()
        # очистка файла после чтения
        open(CMD_FILE, 'w', encoding='utf-8').close()
        return cmd
    return None

def write_response(text):
    with open(RESP_FILE, 'w', encoding='utf-8') as f:
        f.write(text)

def process_command(cmd):
    """Обработка команд, например, вызов g4f."""
    # Можно парсить cmd, тут пример простого вызова
    try:
        # вот пример простого вызова
        response = g4f.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role": "user", "content": cmd}]
        )
        return response
    except Exception as e:
        return f"Ошибка при вызове g4f: {str(e)}"

print("Скрипт запущен, ожидает команд...")

while True:
    command = read_command()
    if command:
        print(f"Получена команда: {command}")
        answer = process_command(command)
        write_response(answer)
        print("Ответ записан в response.txt")
    time.sleep(2)  # интервал проверки файла