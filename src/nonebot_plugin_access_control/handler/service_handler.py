from typing import TextIO, Optional

from ..utils.tree import get_tree_summary
from .utils.service import require_service
from .utils.permission import require_superuser_or_script


@require_superuser_or_script
async def ls(f: TextIO, service_name: Optional[str]):
    service = require_service(service_name or "nonebot")
    summary = get_tree_summary(service, lambda x: x.children, lambda x: x.name)
    f.write(summary)
