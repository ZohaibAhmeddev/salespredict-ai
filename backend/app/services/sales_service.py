
from app.services.sample_sales import sales_data
from app.core.logging import get_logger

logger = get_logger(__name__)


def get_sales_records(
    page: int = 1,
    limit: int = 10,
    search: str | None = None,
    region: str | None = None,
    sort_by: str = "sale_date",
    order: str = "desc",
):
    records = sales_data.copy()

    # Search product and customer
    if search:
        search = search.lower()
        records = [
            sale for sale in records
            if search in sale["product"].lower()
            or search in sale["customer"].lower()
        ]

    # Filter by region
    if region:
        records = [
            sale for sale in records
            if sale["region"].lower() == region.lower()
        ]

    # Sorting
    allowed_sort_fields = {
        "id",
        "product",
        "quantity",
        "revenue",
        "sale_date",
    }

    if sort_by not in allowed_sort_fields:
        sort_by = "sale_date"

    records.sort(
        key=lambda sale: sale[sort_by],
        reverse=(order == "desc"),
    )

    # Pagination
    total_records = len(records)
    start = (page - 1) * limit
    end = start + limit

    paginated_records = records[start:end]

    total_pages = (
        (total_records + limit - 1) // limit
        if total_records else 0
    )
    
    logger.info("Sales records retrieved | total=%s | page=%s",total_records, page)

    return {
        "records": paginated_records,
        "total_records": total_records,
        "page": page,
        "limit": limit,
        "total_pages": total_pages,
    }


def get_sales_summary():
    total_revenue = sum(
        sale["revenue"] for sale in sales_data
    )

    total_orders = len(sales_data)

    total_quantity = sum(
        sale["quantity"] for sale in sales_data
    )
    
    logger.info("Sales summary generated")

    return {
        "total_sales": total_quantity,
        "total_revenue": total_revenue,
        "total_orders": total_orders,
    }
