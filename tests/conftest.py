import os

import pytest


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    """本机环境使用系统自带 Chromium；普通电脑上删掉 executable_path 即可。"""
    exe = os.environ.get("CHROMIUM_PATH", "/opt/hatch/bin/hatch-chromium-sandbox")
    args = dict(browser_type_launch_args)
    if os.path.exists(exe):
        args["executable_path"] = exe
    return args
