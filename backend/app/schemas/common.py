from pydantic import BaseModel
from typing import Any

class HealthResponse(BaseModel):
    status: str
    application: str
    version: str

class MessageResponse(BaseModel):
    message: str

class ApiResponse(BaseModel):
    success: bool
    message: str
    data: Any