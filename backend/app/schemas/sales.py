from datetime import date
from pydantic import BaseModel,Field

class SaleResponse(BaseModel):
    id: int
    product: str
    category: str
    customer: str
    region: str
    quantity: int
    unit_price: float
    revenue: float
    sale_date: date

class SaleListResponse(BaseModel):
    success: bool
    message: str
    data: list[SaleResponse]
    total_records: int
    page: int
    limit: int
    total_pages: int