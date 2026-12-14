from pathlib import Path

def load_and_chunk_docs(
        docs_dir: str = "docs", chunk_size:int = 300, overlap:int = 50
) -> list[dict]:
    chunks = []
    for md_file in sorted(Path(docs_dir).glob("*.md")):
        text = md_file.read_text(encoding="utf-8").strip()
        start= 0
        chunk_idx = 0
        while start<len(text):
            end = start + chunk_size
            chunk_text = text[start:end].strip()
            if chunk_text:
                chunks.append(
                    {
                        "id": f"{md_file.stem}_chunk_{chunk_idx}",
                        "source": md_file.name,
                        "text": chunk_text
                    }
                )
                chunk_idx += 1
            start += chunk_size-overlap
    return chunks

if __name__ == '__main__':
    all_chunks =  load_and_chunk_docs()
    print(f"Total chunks created: {len(all_chunks)}\n")
    for sample in all_chunks[:2]:
        print(f"[{sample['id']}] ({sample['source']}):\n{sample['text']}\n---")
