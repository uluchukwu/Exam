from typing import List, Optional
from schemas.user import UserResponse, UserCreate


users: List[UserResponse] = []
user_id_counter = 1


def create_user(user_data: UserCreate) -> UserResponse:
    global user_id_counter
    new_user = UserResponse(id=user_id_counter, **user_data.dict(), is_active=True)
    users.append(new_user)
    user_id_counter += 1
    return new_user


def get_all_users() -> List[UserResponse]:
    return users


def get_user_by_id(user_id: int) -> Optional[UserResponse]:
    return next((user for user in users if user.id == user_id), None)


def update_user(user_id: int, user_data: UserCreate) -> Optional[UserResponse]:
    user = get_user_by_id(user_id)
    if user:
        user.name = user_data.name
        user.email = user_data.email
        return user
    return None


def delete_user(user_id: int) -> bool:
    global users
    user = get_user_by_id(user_id)
    if user:
        users = [u for u in users if u.id != user_id]
        return True
    return False


def deactivate_user(user_id: int) -> Optional[UserResponse]:
    user = get_user_by_id(user_id)
    if user:
        user.is_active = False
        return user
    return None
