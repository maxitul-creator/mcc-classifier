from pydantic import BaseModel
class Transaction(BaseModel):
    terminal_description: str
    amount: float
    items: list[dict]