import chromadb
from chromadb.utils import embedding_functions
from langchain_text_splitters import MarkdownHeaderTextSplitter

# 1. Настройка бесплатной модели эмбеддингов (скачается сама, ~500МБ)
emb_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="paraphrase-multilingual-MiniLM-L12-v2"
)

# 2. Подключение к локальной базе (создаст папку в текущей директории)
client = chromadb.PersistentClient(path="./my_vector_db")
collection = client.get_or_create_collection(name="oven_catalog", embedding_function=emb_fn)

# 3. Нарезка вашего текста (предположим, файл лежит рядом как catalog.txt)
with open("catalog.txt", "r", encoding="utf-8") as f:
    text = f.read()

headers_to_split_on = [("#", "H1"), ("##", "H2"), ("###", "H3")]
splitter = MarkdownHeaderTextSplitter(headers_to_split_on=headers_to_split_on)
splits = splitter.split_text(text)

# 4. Загрузка в базу
for i, split in enumerate(splits):
    collection.add(
        documents=[split.page_content],
        metadatas=[split.metadata],
        ids=[f"id_{i}"]
    )

print(f"База создана! Добавлено фрагментов: {len(splits)}")
