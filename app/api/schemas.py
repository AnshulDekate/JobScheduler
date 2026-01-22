from pydantic import BaseModel, Field
from typing import List, Literal

# Request schemas
class JobCreateRequest(BaseModel):
    data: List[int] = Field(..., example=[1, 2, 3, 4, 5])
    operation: Literal["square_sum", "cube_sum"]

# Response schemas
class JobCreateResponse(BaseModel):
    job_id: str
    status: str

class JobStatusResponse(BaseModel):
    status: str

class JobResultResponse(BaseModel):
    status: str
    result: int | None = None