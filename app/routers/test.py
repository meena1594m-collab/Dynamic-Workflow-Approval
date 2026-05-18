from fastapi import APIRouter, Depends

from app.dependencies.role_checker import (
    get_current_user
)
from app.dependencies.role_checker import (
    require_role
)

router = APIRouter(
    prefix="/test",
    tags=["Test"]
)


@router.get("/me")
def get_me(current_user=Depends(get_current_user)):

    return {
        "id": current_user.id,
        "name": current_user.name,
        "role": current_user.role
    }
@router.get("/admin-only")
def admin_route(
    current_user=Depends(require_role("Admin"))
):

    return {
        "message": "Welcome Admin"
    }