from io import StringIO

import pytest
from nonebug import App


@pytest.mark.asyncio
async def test_service_ls_handler(app: App):
    from nonebot_plugin_access_control.handler.service_handler import ls
    from nonebot_plugin_access_control.handler.utils.env import ac_set_script_env

    ac_set_script_env()

    EXPECTED = (
        "nonebot_plugin_ac_demo\n"
        "├── group1\n"
        "│   ├── a\n"
        "│   └── b\n"
        "├── c\n"
        "├── d\n"
        "└── tick"
    )

    with StringIO() as f:
        await ls(f, "nonebot_plugin_ac_demo")

        res = f.getvalue()
        assert res.strip() == EXPECTED


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "command",
    [
        "limit ls",
        "limit ls --sbj all",
        "limit add --sbj all --limit 2 --span 1m",
        "service ls",
        "permission ls",
        "permission allow --sbj all",
        "permission deny --sbj all",
        "permission rm --sbj all",
    ],
)
@pytest.mark.parametrize(
    "service", ["missing_plugin", "nonebot_plugin_ac_demo.missing"]
)
async def test_unknown_service(app: App, command: str, service: str):
    from nonebot_plugin_access_control.handler import handle_ac
    from nonebot_plugin_access_control.handler.utils.env import ac_set_script_env

    ac_set_script_env()
    with StringIO() as f:
        await handle_ac(f, f"ac {command} --srv {service}")
        assert f.getvalue() == f"找不到服务 {service}"
