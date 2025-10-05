from datetime import date
from typing import List, Optional
from schemas.enrollment import EnrollmentResponse, EnrollmentCreate
from services import user_service, course_service

enrollments: List[EnrollmentResponse] = []
enrollment_id_counter = 1


def enroll_user(enrollment_data: EnrollmentCreate) -> Optional[EnrollmentResponse]:
    global enrollment_id_counter

    user = user_service.get_user_by_id(enrollment_data.user_id)
    course = course_service.get_course_by_id(enrollment_data.course_id)

    # --- Validation checks ---
    if not user:
        raise ValueError("User not found.")
    if not user.is_active:
        raise ValueError("User is not active.")
    if not course:
        raise ValueError("Course not found.")
    if not course.is_open:
        raise ValueError("Course is closed for enrollment.")

    # Check for duplicate enrollment
    existing = next(
        (e for e in enrollments if e.user_id == user.id and e.course_id == course.id),
        None,
    )
    if existing:
        raise ValueError("User is already enrolled in this course.")

    # Create enrollment
    new_enrollment = EnrollmentResponse(
        id=enrollment_id_counter,
        user_id=user.id,
        course_id=course.id,
        enrolled_date=date.today(),
        completed=False,
    )
    enrollments.append(new_enrollment)
    enrollment_id_counter += 1
    return new_enrollment


def mark_completed(enrollment_id: int) -> Optional[EnrollmentResponse]:
    enrollment = get_enrollment_by_id(enrollment_id)
    if enrollment:
        enrollment.completed = True
        return enrollment
    return None


def get_enrollment_by_id(enrollment_id: int) -> Optional[EnrollmentResponse]:
    return next((e for e in enrollments if e.id == enrollment_id), None)


def get_enrollments_by_user(user_id: int) -> List[EnrollmentResponse]:
    return [e for e in enrollments if e.user_id == user_id]


def get_all_enrollments() -> List[EnrollmentResponse]:
    return enrollments
