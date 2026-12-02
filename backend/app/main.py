from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.router import api_router
from app.core.config import settings
from app.core.logging import setup_logging, get_logger
from app.core.exceptions import AppException
from app.core.handlers import (app_exception_handler, general_exception_handler,)

setup_logging()
logger = get_logger(__name__)


app = FastAPI(
    title = settings.APP_NAME,
    version = settings.App_VERSION,
    description = "SalesPredict AI is a powerful tool that leverages advanced machine learning algorithms to provide accurate sales predictions for businesses. By analyzing historical sales data, market trends, and other relevant factors, SalesPredict AI helps businesses make informed decisions, optimize inventory management, and improve overall sales performance.",
    debug = settings.DEBUG,
)

app.add_exception_handler(AppException, app_exception_handler)
app.add_exception_handler(Exception, general_exception_handler)


#fontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.FRONTEND_URL],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# register version api routers

app.include_router(api_router, prefix="/api/v1")

@app.get("/")
def home():
    
    logger.info("Home endpoint accessed")
    return {
        "status": "running",
        "application": settings.APP_NAME,
        "version": settings.App_VERSION,
    }
    
@app.on_event("startup")
async def startup_event():
       logger.info("%s is starting", settings.APP_NAME),
       
@app.on_event("shutdown")
async def shutdown_event():
       logger.info("%s is shutting down", settings.APP_NAME)