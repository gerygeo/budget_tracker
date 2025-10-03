from datetime import datetime, date
import uuid
from pydantic import BaseModel

# ```json
# {
#   "id": "string",
#   "name": "string",
#   "description": "string",
#   "price": 0.0,
#   "date": "YYYY-MM-DD",
#   "category": "string",
#   "recurring_id": "string | null",
#   "tags": ["string"],
#   "deleted": false,
#   "createdBy": "string",
#   "createDate": "timestamp",
#   "updatedBy": "string",
#   "updateDate": "timestamp"
# }


class ItemBase(BaseModel):
    name: str
    description: str | None = None
    price: float
    purchase_date: date | None = None
    category_id: int
    recurring_id: int | None = None
    tags: list[str] = None

class ItemCreate(ItemBase):
    pass

class ItemOut(ItemBase):
    id: int
    deleted: bool
    created_by: int
    created_date: datetime
    updated_by: int
    updated_date: datetime

    class Config:
        orm_mode = True


# ```json
# {
#   "id": "string",
#   "name": "string",
#   "description": "string",
#   "deleted": false,
#   "createdBy": "string",
#   "createDate": "timestamp",
#   "updatedBy": "string",
#   "updateDate": "timestamp"
# }

class CategoryBase(BaseModel):
    name: str
    description: str | None = None

class CategoryCreate(CategoryBase):
    pass

class CategoryOut(CategoryBase):
    id: int
    deleted: bool
    created_by: int
    created_date: datetime
    updated_by: int
    updated_date: datetime

    class Config:
        orm_mode = True

# ```json
# {
#   "id": "string",
#   "type": "weekly | monthly",
#   "amount": 100.00,
#   "start_date": "YYYY-MM-DD",
#   "end_date": "YYYY-MM-DD | null",
#   "deleted": false,
#   "createdBy": "string",
#   "createDate": "timestamp",
#   "updatedBy": "string",
#   "updateDate": "timestamp"
# }

class BudgetBase(BaseModel):
    type: str
    amount: float
    start_date: datetime
    end_date: datetime | None = None

class BudgetCreate(BudgetBase):
    pass

class Budget(BudgetBase):
    id: uuid.UUID
    deleted: bool
    created_by: int
    created_date: datetime
    updated_by: int
    updated_date: datetime

    class Config:
        orm_mode = True