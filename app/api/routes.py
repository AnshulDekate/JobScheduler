import uuid
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import Job, JobStatus
from app.api.schemas import (
    JobCreateRequest,
    JobCreateResponse,
    JobStatusResponse,
    JobResultResponse,
)
from app.tasks import square_sum, cube_sum

router = APIRouter()

@router.post("/jobs/", response_model=JobCreateResponse)
async def create_job(payload: JobCreateRequest, db: Session = Depends(get_db)):
    job_id = str(uuid.uuid4())

    job = Job(
        id=job_id,
        status=JobStatus.PENDING,
        operation=payload.operation,
        data=payload.data,
    )

    db.add(job)
    db.commit()

    if payload.operation == "square_sum":
        square_sum.delay(job_id)
    elif payload.operation == "cube_sum":
        cube_sum.delay(job_id)

    return {"job_id": job_id, "status": job.status}

@router.get("/jobs/{job_id}/status", response_model=JobStatusResponse)
async def get_status(job_id: str, db: Session = Depends(get_db)):
    job = db.query(Job).filter(Job.id == job_id).first()

    if not job:
        raise HTTPException(404, "Job not found")

    return {"status": job.status}


@router.get("/jobs/{job_id}/result", response_model=JobResultResponse)
async def get_result(job_id: str, db: Session = Depends(get_db)):
    job = db.query(Job).filter(Job.id == job_id).first()

    if not job:
        raise HTTPException(404, "Job not found")

    return {"status": job.status, "result": job.result}