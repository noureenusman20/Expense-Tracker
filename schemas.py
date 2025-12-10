from pydantic import BaseModel

class Expense(BaseModel):
    item: str
    amount: float
    category: str

    
    class Config:
        from_attributes = True