from pydantic import BaseModel


class ResponseMessageDTO(BaseModel):
    status_code: int
    message: str
