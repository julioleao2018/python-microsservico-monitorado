from pydantic import BaseModel

class ResultadoProcessamento(BaseModel):
    status: str
