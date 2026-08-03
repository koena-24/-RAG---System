from app.handbook_processor import HandbookProcessor


def test_extract_text():
    processor = HandbookProcessor("data/student_handbook.pdf")

    pages = processor.extract_text()

    assert len(pages) > 0


def test_chunk_text():
    processor = HandbookProcessor("data/student_handbook.pdf")

    pages = processor.extract_text()

    chunks = processor.chunk_text(pages)

    assert len(chunks) > 0