from pydantic import BaseModel, Field, model_validator

class ProcessRequest(BaseModel):
    file_id: str = Field(pattern=r"^[\w.]+$")
    chunk_size: int = Field(default=800, ge=100, le=1400)
    overlap_size: int = Field(default=100, ge=0)

    @model_validator(mode="after")
    def overlap_smaller_than_chunk(self):
        if self.overlap_size >= self.chunk_size:
            raise ValueError("overlap_size must be smaller than chunk_size")
        return self