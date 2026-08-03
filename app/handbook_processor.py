import fitz


class HandbookProcessor:
    def __init__(self, pdf_path):
        self.pdf_path = pdf_path

    def extract_text(self):
        document = fitz.open(self.pdf_path)

        pages = []

        for page_number in range(len(document)):
            page = document.load_page(page_number)
            text = page.get_text()

            pages.append(
                {
                    "page": page_number + 1,
                    "text": text.strip()
                }
            )

        document.close()

        return pages

    def chunk_text(self, pages, chunk_size=500):
        chunks = []

        for page in pages:
            text = page["text"]

            for i in range(0, len(text), chunk_size):
                chunk = text[i:i + chunk_size]

                chunks.append(
                    {
                        "page": page["page"],
                        "text": chunk
                    }
                )

        return chunks