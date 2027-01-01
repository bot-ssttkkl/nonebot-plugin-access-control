from nonebot_plugin_access_control_api.service.interface import IService
from nonebot_plugin_access_control_api.errors import AccessControlQueryError
from nonebot_plugin_access_control_api.service import get_service_by_qualified_name


def require_service(name: str) -> IService:
    service = get_service_by_qualified_name(name)
    if service is None:
        raise AccessControlQueryError(f"找不到服务 {name}")
    return service
