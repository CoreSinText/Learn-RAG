import ollama
from .config import LANGUAGE_MODEL

class RAGChatbot:
    def __init__(self):
        pass

    def generate_response(self, query, retrieved_knowledge):
        context_str = '\n'.join([f' - {chunk.strip()}' for chunk, similarity in retrieved_knowledge])
        instruction = f'''You are a helpful chatbot.
Answer the user's question based ONLY on the context provided below.
Answer in the same language as the user's question (e.g. English for English questions, Indonesian for Indonesian questions).
If the context is in English but the question is in Indonesian, you MUST translate the relevant information from the context into Indonesian to answer.
Do not just output the English text. Translate and synthesize the answer.

Context:
{context_str}
'''       
        try:
            stream = ollama.chat(
                model=LANGUAGE_MODEL,
                messages=[
                    {'role': 'system', 'content': instruction},
                    {'role': 'user', 'content': query}
                ],
                stream=True
            )
            return stream
        except Exception as e:
            print(f"Error generating response: {e}")
            print(f"Make sure you have pulled the model: `ollama pull {LANGUAGE_MODEL}`")
            return []
