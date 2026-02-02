import os
import sys

# Allow importing from modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from modules.config import DATA_PATH
from modules.storage import VectorDB

def debug_retrieval():
    print("Initializing Database for Debugging...")
    vector_db = VectorDB()
    
    # Load Data
    if os.path.exists(DATA_PATH):
        real_path = DATA_PATH
    else:
        # Fallback for relative path
        alt_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data/raw/cat-fact.txt")
        if os.path.exists(alt_path):
            real_path = alt_path
        else:
            print("Data file not found.")
            return
            
    with open(real_path, "r") as file:
        dataset = file.readlines()
        
    print(f"Ingesting {len(dataset)} items (this might take a few seconds)...")
    for chunk in dataset:
        if chunk.strip():
            vector_db.add_chunk(chunk.strip())
            
    query = "mana lebih bagus pendengaran anjing atau kucing"
    print(f"\nDebugging Query: '{query}'")
    
    results = vector_db.search(query, top_n=5)
    
    print("\nTop 5 Retrieved Results:")
    for i, (chunk, score) in enumerate(results):
        print(f"{i+1}. [Score: {score:.4f}] {chunk}")

if __name__ == "__main__":
    debug_retrieval()
