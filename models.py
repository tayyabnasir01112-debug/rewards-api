from pydantic import BaseModel
from datetime import date

class Transaction(BaseModel):
    customer_id: int
    amount: float
    date: date