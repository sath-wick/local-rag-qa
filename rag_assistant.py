import ollama
from retriever import retrieve_rules

SYSTEM_PROMPT = """You are a strict Action-RPG combat rules referee.
Answer the player's question using ONLY the provided GDD context.

Rules:
1. Answer EVERY part of the player's question accurately.
2. Do not merge or mix separate mechanics together.
3. End your response with the exact source filename in brackets, like [filename.md].
4. If the answer is not explicitly written in the GDD context, reply ONLY: "Not covered in the GDD." """

def ask_gdd(question: str, top_k: int = 2) -> str:
    matches = retrieve_rules(question=question, top_k=top_k)

    context_blocks=[]
    for match in matches:
        context_blocks.append("}]\n"+f"{match['text']}")

    context_text = "\n\n--\n\n".join(context_blocks)

    user_message = f"GDD Context: \n{context_text}\n\nPlayer Question: {question}"
    response = ollama.chat(
        model="llama3.2:3b",
        options={"temperature": 0},
        messages=[
            {"role":"system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_message}
        ]
    )
    return response['message']['content']

if __name__ == '__main__':
    sample_question = "If I try to dash in mid air with 20 stamina points, will I pass or fail, answer in just one word. And tell me what happens if stamina becomes 0"
    print(f"Question: {sample_question}\n")
    print(ask_gdd(sample_question, top_k=3))