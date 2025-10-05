from typing import List, Optional
from schemas.course import CourseResponse, CourseCreate

courses: List[CourseResponse] = []
course_id_counter = 1


def create_course(course_data: CourseCreate) -> CourseResponse:
    global course_id_counter
    new_course = CourseResponse(id=course_id_counter, **course_data.dict(), is_open=True)
    courses.append(new_course)
    course_id_counter += 1
    return new_course


def get_all_courses() -> List[CourseResponse]:
    return courses


def get_course_by_id(course_id: int) -> Optional[CourseResponse]:
    return next((c for c in courses if c.id == course_id), None)


def update_course(course_id: int, course_data: CourseCreate) -> Optional[CourseResponse]:
    course = get_course_by_id(course_id)
    if course:
        course.title = course_data.title
        course.description = course_data.description
        return course
    return None


def delete_course(course_id: int) -> bool:
    global courses
    course = get_course_by_id(course_id)
    if course:
        courses = [c for c in courses if c.id != course_id]
        return True
    return False


def close_enrollment(course_id: int) -> Optional[CourseResponse]:
    course = get_course_by_id(course_id)
    if course:
        course.is_open = False
        return course
    return None
