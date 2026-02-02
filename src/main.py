import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from modules.config import DATA_PATH
from modules.storage import VectorDB
from modules.rag import RAGChatbot

def main():
    print("Initializing RAG System...")
    
    
    vector_db = VectorDB()
    chatbot = RAGChatbot()

    
    print(f"Loading data from {DATA_PATH}...")
    try:
    
        if not os.path.exists(DATA_PATH):
    
           alt_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data/raw/cat-fact.txt")
           if os.path.exists(alt_path):
               real_data_path = alt_path
           else:
               raise FileNotFoundError(f"Could not find data file at {DATA_PATH} or {alt_path}")
        else:
            real_data_path = DATA_PATH
            
        with open(real_data_path, "r") as file:
            dataset = file.readlines()
            print(f'Loaded {len(dataset)} entries.')
    except Exception as e:
        print(f"Error loading data: {e}")
        return

    
    print("Ingesting data into Vector Database... (This may take a moment)")
    success_count = 0
    for i, chunk in enumerate(dataset):
        chunk = chunk.strip()
        if not chunk: continue 
        
        try:
            vector_db.add_chunk(chunk)
            success_count += 1
            if (i+1) % 10 == 0 or (i+1) == len(dataset):
                 print(f'\rProcessing: {i+1}/{len(dataset)} chunks...', end='', flush=True)
        except Exception:
            print("\nStopping ingestion due to error.")
            break
            
    print(f"\nIngestion complete. {success_count} chunks added.")

    
    print("\n" + "="*50)
    print("🤖 RAG Chatbot Ready! (Type 'exit' to quit)")
    print("="*50)
    
    while True:
        try:
            print() 
            input_query = input("Ask me questions : ")
            
            if input_query.lower() in ['exit', 'quit', 'keluar', 'q']:
                print("Goodbye! 👋")
                break
            
            if not input_query.strip():
                continue
            
            print("🔍 Searching knowledge base...")
            retrieved_knowledge = vector_db.search(input_query)

            if not retrieved_knowledge:
                print("⚠️ No relevant info found in the database for that query.")
                
            
            print('\n📄 Retrieved context:')
            for chunk, similarity in retrieved_knowledge:
                print(f'- [{similarity:.2f}] {chunk[:100]}...') 
            
            print('\n🤖 Chatbot response:')
            response_stream = chatbot.generate_response(input_query, retrieved_knowledge)
            
            for chunk in response_stream:
                print(chunk['message']['content'], end='', flush=True)
            print() 
            
        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            print(f"\nAn error occurred: {e}")

if __name__ == "__main__":
    main()
