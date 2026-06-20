from pathlib import Path
from pypdf import PdfReader

from src.rag_pipeline import LocalRAGPipeline

rag = LocalRAGPipeline()

DATA_DIR = "data"

for file in Path(DATA_DIR).iterdir():

    try:

        # Markdown / Text

        if file.suffix.lower() in [".md", ".txt"]:

            with open(
                file,
                "r",
                encoding="utf-8"
            ) as f:

                content = f.read()

        # PDF

        elif file.suffix.lower() == ".pdf":

            pdf = PdfReader(str(file))

            content = ""

            for page in pdf.pages:

                content += page.extract_text() + "\n"

        else:

            continue

        rag.ingest_document(
            file.name,
            content
        )

        print(
            f"Indexed: {file.name}"
        )

    except Exception as e:

        print(
            f"Failed: {file.name}"
        )

        print(e)

print(
    "\nKnowledge Base Indexed Successfully"
)