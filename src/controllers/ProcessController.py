from .BaseController import BaseController
from .StoreController import StoreController
import os
import pymupdf
from langchain_core.documents import Document
from langchain_text_splitters import MarkdownHeaderTextSplitter, RecursiveCharacterTextSplitter
from models import ProcessingEnum

class ProcessController(BaseController):

    def __init__(self, store_id: str):
        super().__init__()

        self.store_id = store_id
        self.store_path = StoreController().get_store_path(store_id=store_id)

    def get_file_extension(self, file_id: str):
        return os.path.splitext(file_id)[-1].lower()

    def get_file_content(self, file_id: str):
        file_path = os.path.join(self.store_path, file_id)

        if not os.path.isfile(file_path):
            return None

        file_ext = self.get_file_extension(file_id=file_id)

        if file_ext == ProcessingEnum.PDF.value:
            with pymupdf.open(file_path) as pdf:
                return [
                    Document(page_content=page.get_text(), metadata={"page": page.number + 1})
                    for page in pdf
                ]

        with open(file_path, encoding="utf-8") as f:
            text = f.read()

        if file_ext == ProcessingEnum.MD.value:
            header_splitter = MarkdownHeaderTextSplitter(
                headers_to_split_on=[("#", "title"), ("##", "section")]
            )
            return header_splitter.split_text(text)

        return [Document(page_content=text)]

    def process_file_content(self, file_content: list, file_id: str,
                            chunk_size: int=100, overlap_size: int=20):

        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=overlap_size,
            length_function=len,
        )

        file_content_texts = [
            rec.page_content
            for rec in file_content
        ]

        file_content_metadata = [
            rec.metadata
            for rec in file_content
        ]

        chunks = text_splitter.create_documents(
            file_content_texts,
            metadatas=file_content_metadata
        )
        for chunk in chunks:
            title = chunk.metadata.get("title")
            section = chunk.metadata.get("section")
            if title and section:
                chunk.page_content = f"{title} - {section}\n{chunk.page_content}"

        return chunks


    
