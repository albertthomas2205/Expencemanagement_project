from pydantic import BaseModel

class ExpenceSchemasIn(BaseModel):
    name: str
    amount: float
    category: str | None = None

class ExpenceSchemas(ExpenceSchemasIn):
    id: int

    class Config:
        orm_mode = True
