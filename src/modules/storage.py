import ollama
from .config import EMBEDDING_MODEL

class VectorDB:
    def __init__(self):
        self.db = []

    def add_chunk(self, chunk):        
        try:
            response = ollama.embed(model=EMBEDDING_MODEL, input=chunk)
            embedding = response["embeddings"][0]
            self.db.append((chunk, embedding))
        except Exception as e:
            print(f"Error embedding chunk: {e}")
            print(f"Make sure you have pulled the model: `ollama pull {EMBEDDING_MODEL}`")
            raise e

    def _cosine_similarity(self, a, b):        
        dot_product = sum(x * y for x, y in zip(a, b))
        norm_a = sum(x ** 2 for x in a) ** 0.5
        norm_b = sum(x ** 2 for x in b) ** 0.5
        
        if norm_a == 0 or norm_b == 0:
            return 0.0
            
        return dot_product / (norm_a * norm_b)

    def search(self, query, top_n=3):        
        try:
            response = ollama.embed(model=EMBEDDING_MODEL, input=query)
            query_embedding = response["embeddings"][0]
            
            similarities = []
            for chunk, embedding in self.db:
                similarity = self._cosine_similarity(query_embedding, embedding)
                similarities.append((chunk, similarity))

            similarities.sort(key=lambda x: x[1], reverse=True)
            return similarities[:top_n]
        except Exception as e:
            print(f"Error searching: {e}")
            return []
