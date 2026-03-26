import json
from openai import OpenAI  # Используем стандартный клиент

# Настройки DeepSeek
API_KEY = "sk-be9a3971dffa48929eadcbbcf3c6775a"
BASE_URL = "https://api.deepseek.com"
DATA_FILE = r'C:\Users\kozlo\Desktop\D\Projects\gpt_chat\data.json'

# Инициализируем клиент
client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

def save_list_to_file(filename, data):
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            json.dump(data, file, ensure_ascii=False, indent=4)
    except Exception as e:
        print(f"Ошибка записи: {e}")

def read_list_from_file(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def chat(user_input):
    history = read_list_from_file(DATA_FILE)
    history.append({"role": "user", "content": user_input})
    
    # Ограничиваем контекст (последние 10 сообщений)
    api_messages = history[-10:]

    print("DeepSeek думает...", end="\r")

    try:
        response = client.chat.completions.create(
            model="deepseek-chat", # Основная модель V3
            messages=api_messages,
            stream=False
        )
        answer = response.choices[0].message.content
            
    except Exception as e:
        answer = f"Ошибка подключения к DeepSeek: {str(e)}"

    print(f"\nAI: {answer}")
    
    history.append({"role": "assistant", "content": answer})
    save_list_to_file(DATA_FILE, history)

if __name__ == "__main__":
    print("--- Чат на базе DeepSeek API запущен ---")
    print("(выход: exit, очистка истории: /clear)")
    while True:
        try:
            text = input("\nВы: ").strip()
            if not text: continue
            if text.lower() in ['exit', 'quit', 'выход']: break
            if text.lower() == '/clear':
                save_list_to_file(DATA_FILE, [])
                print("История очищена!")
                continue
            chat(text)
        except KeyboardInterrupt:
            break



"sk-be9a3971dffa48929eadcbbcf3c6775a"