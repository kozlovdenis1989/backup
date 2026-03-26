
import os
import json


def find_and_save_files(root_dir, file_list, output_json_path):
    """Функция для поиска и сохранения файлов (или содержимого папок) в формате JSON.
    :param root_dir: корневая директория для поиска.
    :param file_list: список файлов и папок для поиска.
    :param output_json_path: путь к выходному JSON файлу для сохранения данных.
    """
    files_data = []  # Список для хранения данных о найденных файлах
    count = 0  # Счетчик найденных файлов

    # Используем os.walk для рекурсивного обхода всех папок в указанной директории
    for dirpath, dirnames, filenames in os.walk(root_dir):
        # Проверяем все элементы из file_list
        for item in file_list:
            # Если элемент является файлом, проверяем его наличие в текущей папке
            if item in filenames:
                file_path = os.path.join(dirpath, item)  # Полный путь к файлу
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        file_content = f.read()  # Чтение содержимого файла
                        files_data.append({"role": "user", "content": file_path + "\n" + file_content})  # Сохраняем данные
                        count += 1
                except Exception as e:
                    print(f"Ошибка при чтении файла {file_path}: {e}")


    # Сначала, ищем указанные файлы в корневой директории
    for item in file_list:
        # Полный путь к элементу в корневой директории
        item_path = os.path.join(root_dir, item)

        # Если элемент является файлом, проверяем его наличие
        if os.path.isfile(item_path):
            try:
                with open(item_path, 'r', encoding='utf-8') as f:
                    file_content = f.read()  # Чтение содержимого файла
                files_data.append({"role": "user", "content": item_path + "\n" + file_content})  # Сохраняем данные
                count += 1
            except Exception as e:
                print(f"Ошибка при чтении файла {item_path}: {e}")

        # Если элемент является папкой, собираем все файлы в этой папке
        elif os.path.isdir(item_path):
            # Рекурсивно просматриваем содержимое папки
            for root, dirs, files in os.walk(item_path):
                for file_name in files:
                    file_path = os.path.join(root, file_name)  # Абсолютный путь к файлу
                    try:
                        with open(file_path, 'r', encoding='utf-8') as f:
                            file_content = f.read()  # Чтение содержимого файла
                        files_data.append({"role": "user", "content": file_path + "\n\n\n" + file_content})  # Сохраняем данные
                        count += 1
                    except Exception as e:
                        print(f"Ошибка при чтении файла {file_path}: {e}")
    # Проверяем, были ли найдены файлы
    if not files_data:
        print("Ни один указанный файл не найден.")
    else:
        try:
            # Сохраняем данные в JSON файл
            with open(output_json_path, 'w', encoding='utf-8') as json_file:
                json.dump(files_data, json_file, ensure_ascii=False, indent=4)
            print(f"Результат успешно сохранён в {output_json_path}")
        except Exception as e:
            print(f"Ошибка при сохранении JSON-файла: {e}")

# Пример использования скрипта
if __name__ == "__main__":
    # Абсолютный путь к папке, где будем искать файлы и папки
    root_directory = "C:\Users\kozlo\Desktop\D\Projects\playwrite"
    # Список файлов для поиска
    file_names_to_find = [
        "C:/Users/kozlo/Desktop/Projects/selenium_test/pages",
        "C:/Users/kozlo/Desktop/Projects/selenium_test/tests",
       

        
    ]


    # Путь для сохранения результата в формате JSON
    output_json_file = r"C:\Users\kozlo\Desktop\Projects\gpt_chat\scanner_data\data.json"
    # Вызов функции поиска и сохранения файлов
    find_and_save_files(root_directory, file_names_to_find, output_json_file)