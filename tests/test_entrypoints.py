import importlib


def test_main_module_imports_cleanly():
    module = importlib.import_module("reasoning_agent.main")
    assert hasattr(module, "main")


def test_package_has_module_entrypoint():
    module = importlib.import_module("reasoning_agent.__main__")
    assert hasattr(module, "main")
