import logging

from fastapi import Request
from fastapi.responses import JSONResponse

from app.core.exceptions import AppException

logger = logging.getLogger(__name__)

async def app_exception_handler(request: Request, exc: AppException):
    logger.warning("%s %s | %s", request.method, request.url.path, exc.message)
    return JSONResponse(
        status_code=exc.status_code,
        content ={
            "success": False,
            "message": exc.message,
            "error":{
                "code": exc.error_code,
            }
        }
    )

async def general_exception_handler(request: Request, exc: Exception):
    
    logger.exception("unhandled error on %s %s", request.method, request.url.path)
    
    return JSONResponse(
        status_code = 500,
        content ={
            "success": False,
            "message": "An internal server error occurred",
            "error":{
                "code": "INTERNAL_SERVER_ERROR",
            }
        }
    )
    