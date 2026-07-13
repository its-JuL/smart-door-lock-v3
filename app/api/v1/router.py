from fastapi import APIRouter

from app.api.v1.endpoints import (
users, 
roles, 
user_roles, 
permission,
role_permission,
device,
device_user,
auth_modes,
auth_credentials
)

api_router = APIRouter(
    prefix="/api/v1"
)

api_router.include_router(users.router)
api_router.include_router(roles.router)
api_router.include_router(user_roles.router)
api_router.include_router(permission.router)
api_router.include_router(role_permission.router)
api_router.include_router(device.router)
api_router.include_router(device_user.router)
api_router.include_router(auth_modes.router)
api_router.include_router(auth_credentials.router)