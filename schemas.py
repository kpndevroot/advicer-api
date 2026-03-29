from pydantic import BaseModel


class AdviceCreate(BaseModel):
    text: str


class AdviceResponse(BaseModel):
    id: int
    text: str

    class Config:
        from_attributes = True
