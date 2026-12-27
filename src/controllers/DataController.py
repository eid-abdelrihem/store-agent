from .BaseController import BaseController
from .StoreController import StoreController

from fastapi import UploadFile 
from models import ResponseSignal
import re
import os

class DataController(BaseController):
    def __init__(self):
        super().__init__()
        self.size_scale=1048576 # convert MB to bytes

    def validate_uploaded_file(self,file:UploadFile):
        if file.content_type not in self.app_settings.FILE_ALLOWED_TYPES:
            return False,ResponseSignal.FILE_TYPE_NOT_SUPPORTED.value
        
        if file.size == 0:
            return False, ResponseSignal.FILE_EMPTY.value

        if file.size > self.app_settings.FILE_MAX_SIZE * self.size_scale:
            return False,ResponseSignal.FILE_SIZE_EXCEEDED.value
    
        return True, ResponseSignal.FILE_VALIDATED_SUCCESS.value

    
    def generate_unique_filepath(self, orig_file_name: str, store_id: str):

        random_key = self.generate_random_string()
        store_path = StoreController().get_store_path(store_id=store_id)

        cleaned_file_name = self.get_clean_file_name(
            orig_file_name=orig_file_name
        )

        new_file_path = os.path.join(
            store_path,
            random_key + "_" + cleaned_file_name
        )

        while os.path.exists(new_file_path):
            random_key = self.generate_random_string()
            new_file_path = os.path.join(
                store_path,
                random_key + "_" + cleaned_file_name
            )

        return new_file_path, random_key + "_" + cleaned_file_name

    def get_clean_file_name(self, orig_file_name: str):

        # Replace spaces first: the next line removes any that are left.
        cleaned_file_name = orig_file_name.strip().replace(" ", "_")
        
        cleaned_file_name = re.sub(r'[^\w.]', '', cleaned_file_name)

        return cleaned_file_name



