import chromadb

client = chromadb.PersistentClient(path="/rag_db")
collection = client.get_or_create_collection(
    name="my-collection",
)
