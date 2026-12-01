
from fastapi import APIRouter, Query
from app.services.sales_service import (
    get_sales_records,
    get_sales_summary,
)
from app.schemas.common import ApiResponse

router = APIRouter(prefix="/sales", tags=["Sales"])


@router.get("/")
def get_sales(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    search: str | None = None,
    region: str | None = None,
    sort_by: str = "sale_date",
    order: str = "desc",
):
    result = get_sales_records(
        page=page,
        limit=limit,
        search=search,
        region=region,
        sort_by=sort_by,
        order=order,
    )

    return {
        "success": True,
        "message": "Sales records retrieved successfully",
        "data": result["records"],
        "total_records": result["total_records"],
        "page": result["page"],
        "limit": result["limit"],
        "total_pages": result["total_pages"],
    }


@router.get("/summary", response_model=ApiResponse)
def sales_summary():
    return {
        "success": True,
        "message": "Sales summary retrieved successfully",
        "data": get_sales_summary(),
    }
