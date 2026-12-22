
from pathlib import Path
import re

PROJECT_ROOT = Path(__file__).resolve().parents[2]
KNOWLEDGE_BASE_DIR = PROJECT_ROOT / "data" / "knowledge_base"

def extract_metadata(content, file_path):

    def extract(pattern, default="UNKNOWN"):
        match = re.search(
            pattern,
            content,
            re.IGNORECASE | re.MULTILINE
        )
        return match.group(1).strip() if match else default

    return {
        "source": file_path.name,
        "document_name": extract(r"DOCUMENT:\s*(.+)"),
        "version": extract(r"VERSION:\s*(.+)"),
        "effective_date": extract(r"EFFECTIVE_DATE:\s*(.+)"),
        "status": extract(r"STATUS:\s*(.+)")
    }

def load_documents():

    documents = []

    if not KNOWLEDGE_BASE_DIR.exists():
        raise FileNotFoundError(
            f"Knowledge base directory not found: {KNOWLEDGE_BASE_DIR}"
        )

    for file_path in sorted(KNOWLEDGE_BASE_DIR.iterdir()):

        if not file_path.is_file():
            continue

        content = ""

        if file_path.suffix.lower() == ".txt":
            content = file_path.read_text(encoding="utf-8-sig")

        elif file_path.suffix.lower() == ".pdf":
            try:
                from pypdf import PdfReader

                reader = PdfReader(str(file_path))
                content = "\n".join(
                    page.extract_text() or ""
                    for page in reader.pages
                )
            except ImportError:
                print(
                    f"Skipping PDF (pypdf not installed): {file_path.name}"
                )
                continue

        else:
            continue

        if not content.strip():
            print(f"Skipping empty document: {file_path.name}")
            continue

        metadata = extract_metadata(content, file_path)

        documents.append({
            "content": content.strip(),
            "metadata": metadata
        })

    return documents

if __name__ == "__main__":

    loaded_documents = load_documents()

    print(f"\nDocuments loaded: {len(loaded_documents)}")

    for document in loaded_documents:

        metadata = document["metadata"]

        print("\n" + "=" * 50)
        print("Document:", metadata["document_name"])
        print("Source:", metadata["source"])
        print("Version:", metadata["version"])
        print("Effective date:", metadata["effective_date"])
        print("Status:", metadata["status"])