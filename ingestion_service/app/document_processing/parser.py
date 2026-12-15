from llama_index.readers.docling import DoclingReader


class PDFParser:

    def __init__(self):
        self.reader = DoclingReader()

    def parse(self, file_path: str):

        documents = self.reader.load_data(
            file_path=file_path
        )

        return documents