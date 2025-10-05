from fastapi import APIRouter, HTTPException, status
from typing import List
from schemas.enrollment import EnrollmentCreate, EnrollmentResponse
from services import enrollment_service

router = APIRouter(prefix="/enrollments", tags=["Enrollments"])


@router.post("/", response_model=EnrollmentResponse, status_code=status.HTTP_201_CREATED)
def enroll_user(enrollment: EnrollmentCreate):
    try:
        return enrollment_service.enroll_user(enrollment)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.patch("/{enrollment_id}/complete", response_model=EnrollmentResponse)
def mark_completed(enrollment_id: int):
    enrollment = enrollment_service.mark_completed(enrollment_id)
    if not enrollment:
        raise HTTPException(status_code=404, detail="Enrollment not found")
    return enrollment


@router.get("/", response_model=List[EnrollmentResponse])
def list_all_enrollments():
    return enrollment_service.get_all_enrollments()


@router.get("/user/{user_id}", response_model=List[EnrollmentResponse])
def list_user_enrollments(user_id: int):
    return enrollment_service.get_enrollments_by_user(user_id)
