
from modules.rag.document_loader import load_documents

def split_text(text, chunk_size=500, overlap=100):
    """
    Split document text into overlapping chunks.
    """

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero.")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk_size.")

    words = text.split()
    chunks = []

    start = 0

    while start < len(words):

        end = start + chunk_size
        chunk = " ".join(words[start:end])

        if chunk.strip():
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks

def create_document_chunks():

    documents = load_documents()
    all_chunks = []

    for document in documents:

        metadata = document["metadata"]

        chunks = split_text(document["content"])

        for index, chunk in enumerate(chunks):

            all_chunks.append({
                "chunk_id": (
                    f"{metadata['source']}_chunk_{index + 1}"
                ),
                "content": chunk,
                "metadata": {
                    "source": metadata["source"],
                    "document_name": metadata["document_name"],
                    "version": metadata["version"],
                    "effective_date": metadata["effective_date"],
                    "status": metadata["status"],
                    "chunk_number": index + 1
                }
            })

    return all_chunks

if __name__ == "__main__":

    chunks = create_document_chunks()

    print(f"\nTotal document chunks: {len(chunks)}")

    for chunk in chunks[:5]:

        print("\n" + "=" * 60)
        print("Chunk ID:", chunk["chunk_id"])
        print("Source:", chunk["metadata"]["source"])
        print("Version:", chunk["metadata"]["version"])
        print("Content:", chunk["content"][:250])