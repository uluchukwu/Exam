from fastapi import APIRouter, HTTPException, status
from typing import List
from schemas.course import CourseCreate, CourseResponse
from services import course_service

router = APIRouter(prefix="/courses", tags=["Courses"])


@router.post("/", response_model=CourseResponse, status_code=status.HTTP_201_CREATED)
def create_course(course: CourseCreate):
    return course_service.create_course(course)


@router.get("/", response_model=List[CourseResponse])
def list_courses():
    return course_service.get_all_courses()


@router.get("/{course_id}", response_model=CourseResponse)
def get_course(course_id: int):
    course = course_service.get_course_by_id(course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course


@router.put("/{course_id}", response_model=CourseResponse)
def update_course(course_id: int, course: CourseCreate):
    updated = course_service.update_course(course_id, course)
    if not updated:
        raise HTTPException(status_code=404, detail="Course not found")
    return updated


@router.delete("/{course_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_course(course_id: int):
    deleted = course_service.delete_course(course_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Course not found")
    return


@router.patch("/{course_id}/close", response_model=CourseResponse)
def close_enrollment(course_id: int):
    course = course_service.close_enrollment(course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course
