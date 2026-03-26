import chromadb
from chromadb.utils import embedding_functions

emb_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="paraphrase-multilingual-MiniLM-L12-v2"
)

client = chromadb.PersistentClient(path="./my_vector_db")
collection = client.get_collection(name="oven_catalog", embedding_function=emb_fn)

def quick_search(query, k=10):
    results = collection.query(query_texts=[query], n_results=k)
    return results['documents'][0]

# ТЕСТ
query = "".join([
    "ДТПК", 
    "ТХА", 
    "тип K", 
    "1200 градусов", 
    "керамический чехол", 
    "корунд", 
    "ХН78Т", 
    "ДТПК065", 
    "ДТПК045", 
    "жаропрочная сталь", 
    "высокотемпературный датчик"
])
matches = quick_search(query)

for i, doc in enumerate(matches):
    print(f"--- Результат {i+1} ---\n{doc[:500]}...\n")
