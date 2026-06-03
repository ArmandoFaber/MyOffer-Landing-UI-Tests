import os

import pytest


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "viewport": {"width": 1920, "height": 1080},
    }


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    slow_mo = int(os.getenv("SLOW_MO", "0"))

    return {
        **browser_type_launch_args,
        "slow_mo": slow_mo,
    }
