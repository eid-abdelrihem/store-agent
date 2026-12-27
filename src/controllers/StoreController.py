from .BaseController import BaseController
from fastapi import UploadFile
from models import ResponseSignal
import os

class StoreController(BaseController):
    
    def __init__(self):
        super().__init__()

    def get_store_path(self, store_id: str):
        store_dir = os.path.join(
            self.files_dir,
            store_id
        )

        if not os.path.exists(store_dir):
            os.makedirs(store_dir)

        return store_dir
