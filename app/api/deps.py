from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.repositories.user_repository import UserRepository
from app.services.user_service import UserService
from app.repositories.role_repository import RoleRepository
from app.services.role_service import RoleService
from app.repositories.user_role_repository import UserRoleRepository
from app.services.user_role_service import UserRoleService
from app.repositories.permission_repository import PermissionRepository
from app.services.permission_service import PermissionService
from app.repositories.role_permission_repository import RolePermissionRepository
from app.services.role_permission_service import RolePermissionService
from app.repositories.device_repository import DeviceRepository
from app.services.device_service import DeviceService
from app.repositories.device_user_repository import DeviceUserRepository
from app.services.device_user_service import DeviceUserService
from app.repositories.auth_mode_repository import AuthModeRepository
from app.services.auth_mode_service import AuthModeService
from app.repositories.auth_credential_repository import AuthCredentialRepository
from app.services.auth_credential_service import AuthCredentialService

def get_user_repository(
    db: Session = Depends(get_db),
) -> UserRepository:
    return UserRepository(db)

def get_user_service(
    repository: UserRepository = Depends(get_user_repository),
) -> UserService:
    return UserService(repository)

def get_role_repository(
    db: Session = Depends(get_db),
) -> RoleRepository:
    return RoleRepository(db)

def get_role_service(
    repository: RoleRepository = Depends(get_role_repository),
) -> RoleService:
    return RoleService(repository)

def get_user_role_repository(
    db: Session = Depends(get_db),
):
    return UserRoleRepository(db)

def get_user_role_service(
    user_role_repository: UserRoleRepository = Depends(get_user_role_repository),
    user_repository: UserRepository = Depends(get_user_repository),
    role_repository: RoleRepository = Depends(get_role_repository),
):
    return UserRoleService(
        user_role_repository,
        user_repository,
        role_repository,
    )

def get_permission_repository(
    db: Session = Depends(get_db),
):
    return PermissionRepository(db)


def get_permission_service(
    repository: PermissionRepository = Depends(
        get_permission_repository
    ),
):
    return PermissionService(repository)

def get_role_permission_repository(
    db: Session = Depends(get_db),
):
    return RolePermissionRepository(db)

def get_role_permission_service(
    role_permission_repository: RolePermissionRepository = Depends(get_role_permission_repository),
    role_repository: RoleRepository = Depends(get_role_repository),
    permission_repository: PermissionRepository = Depends(get_permission_repository),
):
    return RolePermissionService(
        role_permission_repository,
        role_repository,
        permission_repository,
    )

def get_device_repository(
    db: Session = Depends(get_db),
):
    return DeviceRepository(db)


def get_device_service(
    repository: DeviceRepository = Depends(
        get_device_repository
    ),
):
    return DeviceService(repository)

def get_device_user_repository(
    db: Session = Depends(get_db),
):
    return DeviceUserRepository(db)


def get_device_user_service(
    device_user_repository: DeviceUserRepository = Depends(get_device_user_repository),
    device_repository: DeviceRepository = Depends(get_device_repository),
    user_repository: UserRepository = Depends(get_user_repository),
):
    return DeviceUserService(
        device_user_repository,
        device_repository,
        user_repository,
    )

def get_auth_mode_repository(
    db: Session = Depends(get_db),
):
    return AuthModeRepository(db)


def get_auth_mode_service(
    auth_mode_repository: AuthModeRepository = Depends(get_auth_mode_repository),
    device_repository: DeviceRepository = Depends(get_device_repository),
):
    return AuthModeService(
        auth_mode_repository,
        device_repository,
    )

def get_auth_credential_repository(
    db: Session = Depends(get_db),
):
    return AuthCredentialRepository(db)


def get_auth_credential_service(
    credential_repository: AuthCredentialRepository = Depends(
        get_auth_credential_repository
    ),
    auth_mode_repository: AuthModeRepository = Depends(
        get_auth_mode_repository
    ),
    user_repository: UserRepository = Depends(
        get_user_repository
    ),
):
    return AuthCredentialService(
        credential_repository,
        auth_mode_repository,
        user_repository,
    )