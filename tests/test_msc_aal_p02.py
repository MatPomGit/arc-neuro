"""Include the MSC-AAL-P02 contract suite in root unittest discovery."""
import importlib.util
import unittest
from pathlib import Path


def load_tests(loader, tests, pattern):
    directory = (Path(__file__).resolve().parents[1] / "manuscripts" /
                 "MSC-AAL-P02" / "tests")
    suite = unittest.TestSuite()
    for path in sorted(directory.glob("test_*.py")):
        spec = importlib.util.spec_from_file_location("msc_aal_p02_" + path.stem, path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        suite.addTests(loader.loadTestsFromModule(module))
    return suite
