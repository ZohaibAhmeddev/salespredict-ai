from fastapi import APIRouter
from app.services.sales_service import (
    get_sales_records,
    get_sales_summary
)
from app.schemas.common import ApiResponse

router = APIRouter(
    prefix ="/sales",
    tags = ["Sales"]
)

@router.get("/", response_model=ApiResponse)
def get_sales():
    records = get_sales_records()

    return {
        "success": True,
        "message": "Sales records retrieved successfully",
        "data":{
            "records": records,
            "total_records": len(records)
        }
    }

@router.get("/summary", response_model=ApiResponse)
def sale_summary():
    return {
        "success": True,
        "message": "Sales summary retrieved successfully",
        "data": get_sales_summary()
    }
