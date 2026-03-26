import pytesseract
from pdf2image import convert_from_path
import os

# УКАЖИТЕ ПУТЬ К ВАШЕМУ TESSERACT
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def pdf_to_structured_text(pdf_path):
    # Конвертируем PDF в список картинок (нужен poppler в системе)
    pages = convert_from_path(pdf_path, dpi=300)
    
    with open("raw_catalog_data.txt", "w", encoding="utf-8") as f:
        for i, page in enumerate(pages):
            # Распознаем текст (русский + английский)
            text = pytesseract.image_to_string(page, lang='rus+eng')
            f.write(f"--- СТРАНИЦА {i+1} ---\n")
            f.write(text)
            print(f"Страница {i+1} готова")