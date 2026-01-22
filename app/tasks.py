import time
import os
from celery import Celery
from sqlalchemy.orm import Session

from app.db import DATABASE_URL, SessionLocal
from app.models import Job, JobStatus

celery_app = Celery(
    "worker",
    broker=os.getenv("BROKER"),
    backend="db+"+DATABASE_URL,
)

def _update_status(db: Session, job: Job, status: JobStatus, result=None):
    job.status = status
    if result is not None:
        job.result = result
    db.commit()


@celery_app.task(name="square_sum")
def square_sum(job_id: str):
    db: Session = SessionLocal()
    try:
        job = db.query(Job).filter(Job.id == job_id).first()
        _update_status(db, job, JobStatus.IN_PROGRESS)

        time.sleep(2)
        result = sum(x * x for x in job.data)

        _update_status(db, job, JobStatus.SUCCESS, result)

    except Exception:
        db.rollback()
        _update_status(db, job, JobStatus.FAILED)
        raise
    finally:
        db.close()


@celery_app.task(name="cube_sum")
def cube_sum(job_id: str):
    db: Session = SessionLocal()
    try:
        job = db.query(Job).filter(Job.id == job_id).first()
        _update_status(db, job, JobStatus.IN_PROGRESS)

        time.sleep(5)
        result = sum(x * x * x for x in job.data)

        _update_status(db, job, JobStatus.SUCCESS, result)

    except Exception:
        db.rollback()
        _update_status(db, job, JobStatus.FAILED)
        raise
    finally:
        db.close()