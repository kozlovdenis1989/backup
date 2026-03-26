import os

# Определяем структуру проекта как список директорий и файлов
structure = {
    "books_rest": {
        "app": {
            "__init__.py": "",
            "main.py": "# Основной файл с FastAPI приложением\n\nfrom fastapi import FastAPI\n\napp = FastAPI()",
            "models": {
                "__init__.py": "",
                "table.py": "# Модель для таблиц\n\nfrom sqlalchemy import Column, Integer, String\nfrom database import Base\n\nclass Table(Base):\n    __tablename__ = 'tables'\n\n    id = Column(Integer, primary_key=True, index=True)\n    name = Column(String)\n    capacity = Column(Integer)",
                "reservation.py": "# Модель для бронирования\n\nfrom sqlalchemy import Column, Integer, ForeignKey\nfrom sqlalchemy.orm import relationship\nfrom database import Base\n\nclass Reservation(Base):\n    __tablename__ = 'reservations'\n\n    id = Column(Integer, primary_key=True, index=True)\n    table_id = Column(Integer, ForeignKey('tables.id'))\n    table = relationship('Table')"
            },
            "schemas": {
                "__init__.py": "",
                "table.py": "# Схема для таблиц\n\nfrom pydantic import BaseModel\n\nclass TableSchema(BaseModel):\n    id: int\n    name: str\n    capacity: int\n\n    class Config:\n        orm_mode = True",
                "reservation.py": "# Схема для бронирования\n\nfrom pydantic import BaseModel\n\nclass ReservationSchema(BaseModel):\n    id: int\n    table_id: int\n\n    class Config:\n        orm_mode = True"
            },
            "services": {
                "__init__.py": "",
                "reservation.py": "# Логика бронирования\n\nclass ReservationService:\n    def create_reservation(self, table_id):\n        # Логика создания бронирования\n        pass"
            },
            "routers": {
                "__init__.py": "",
                "tables.py": "# Роуты для работы с таблицами\n\nfrom fastapi import APIRouter\n\nrouter = APIRouter()\n\n@router.get('/tables')\ndef get_tables():\n    return []",
                "reservations.py": "# Роуты для работы с бронями\n\nfrom fastapi import APIRouter\n\nrouter = APIRouter()\n\n@router.post('/reservations')\ndef create_reservation():\n    return {'status': 'Reservation created'}"
            }
        },
        "alembic": {},  # Миграции базы данных
        "docker": {
            "Dockerfile": "# Dockerfile для FastAPI приложения\n\nFROM python:3.9\n\nWORKDIR /app\n\nCOPY requirements.txt ./\n\nRUN pip install --no-cache-dir -r requirements.txt\n\nCOPY . .\n\nEXPOSE 8000\n\nCMD [\"uvicorn\", \"app.main:app\", \"--host\", \"0.0.0.0\", \"--port\", \"8000\", \"--reload\"]",
            "docker-compose.yml": "version: '3.8'\n\nservices:\n  web:\n    build: ./\n    ports:\n      - \"8000:8000\"\n    volumes:\n      - .:/app\n\n  db:\n    image: postgres:13\n    environment:\n      POSTGRES_USER: your_db_user\n      POSTGRES_PASSWORD: your_db_password\n      POSTGRES_DB: your_db_name\n",
            "requirements.txt": "fastapi==0.68.0\nuvicorn[standard]==0.15.0\nsqlalchemy==1.4.27\npsycopg2-binary==2.9.1\n"
        },
        "tests": {
            "test_reservation.py": "# Тесты для резервирования\n\ndef test_create_reservation():\n    assert True  # Напишите ваши тесты здесь"
        },
        "README.md": "# Book REST API\n\nЭто простое приложение на FastAPI для управления бронированиями."
    }
}

# Функция для создания структуры директорий и файлов
def create_structure(base_path, structure):
    for name, content in structure.items():
        # Определяем полный путь к текущему объекту
        path = os.path.join(base_path, name)
        
        # Если это словарь, значит создаем директорию
        if isinstance(content, dict):
            os.makedirs(path, exist_ok=True)  # Создаем директорию и игнорируем ошибку, если она уже существует
            create_structure(path, content)  # Рекурсивно создаем содержимое
        else:
            # Создаем файл с заданным содержимым
            with open(path, 'w') as file:
                file.write(content)

# Запускаем создание структуры, указав путь к текущему каталогу
create_structure("/home/denis/pythonProject/netology/books_rest", structure)  # Замените на нужный путь

print("Структура проекта успешно создана!")