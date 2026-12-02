"""Include the MSC-AAL-P02 contract suite in root unittest discovery."""
import importlib.util
import unittest
from pathlib import Path


def load_tests(loader, tests, pattern):
    path = (Path(__file__).resolve().parents[1] / "manuscripts" /
            "MSC-AAL-P02" / "tests" / "test_simulator.py")
    spec = importlib.util.spec_from_file_location("msc_aal_p02_tests", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return loader.loadTestsFromModule(module)
