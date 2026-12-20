import ollama
from retriever import retrieve_rules
import re 

SYSTEM_PROMPT = """Answer using ONLY the provided GDD context.
Output these exact four lines:

Asked term: <the exact action or stat requested in the question>
Verbatim quote: <copy the single closest sentence from the context, or NONE>
Exact match: <Yes ONLY if the quote explicitly defines the asked term without renaming it, otherwise No>
Answer: <If Yes, answer from the quote. If No, state clearly that the asked term is not specified in the GDD; you may then mention the quote as a different stat/mechanic.>"""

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
    raw_output = response["message"]["content"]
    match_status = re.search(r"Exact match:\s*(yes|no)", raw_output, re.IGNORECASE)
    answer_match = re.search(r"Answer:\s*(.+)", raw_output, re.IGNORECASE | re.DOTALL)

    if match_status and match_status.group(1).lower() == 'no':
        return "Not covered in the GDD"

    answer = answer_match.group(1).strip() if answer_match else response.strip()
    return answer
if __name__ == '__main__':
    sample_question = """What is the attack range of standard enemy?"""
    print(f"Question: {sample_question}\n")
    print(ask_gdd(sample_question, top_k=3))