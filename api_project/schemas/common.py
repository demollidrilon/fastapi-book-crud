from pydantic import BaseModel
from typing import Any, Dict, Optional

class ErrorDetail(BaseModel):
    message: str
    field: Optional[str] = None

class ErrorResponse(BaseModel):
    success: bool = False
    traceId: str
    error: Dict[str, Any]