from transformers import pipeline

llm = pipeline(
    "text2text-generation",
    model="google/flan-t5-small",
    max_new_tokens=200
)

def generate_answer(context, question):
    prompt = f"""
Answer the question using the context below.

Context:
{context}

Question:
{question}
"""
    return llm(prompt)[0]["generated_text"]
