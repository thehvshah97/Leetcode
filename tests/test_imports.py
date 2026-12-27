"""Smoke tests verifying every solution module imports cleanly and has a docstring."""

import ast
import importlib
import pathlib
import unittest

SOLUTIONS_DIR = pathlib.Path(__file__).resolve().parent.parent / "solutions"


def _solution_modules() -> list[tuple[str, pathlib.Path]]:
    modules = []
    for path in sorted(SOLUTIONS_DIR.rglob("*.py")):
        if path.name == "__init__.py":
            continue
        rel = path.relative_to(SOLUTIONS_DIR.parent).with_suffix("")
        mod_name = ".".join(rel.parts)
        modules.append((mod_name, path))
    return modules


class TestAllModules(unittest.TestCase):
    def test_all_modules_import_and_have_docstrings(self) -> None:
        modules = _solution_modules()
        self.assertGreater(len(modules), 100)
        for mod_name, path in modules:
            with self.subTest(module=mod_name):
                mod = importlib.import_module(mod_name)
                self.assertIsNotNone(mod.__doc__, f"Missing module docstring: {mod_name}")
                self.assertTrue(mod.__doc__.strip(), f"Empty module docstring: {mod_name}")
                tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
                for node in ast.walk(tree):
                    if isinstance(node, ast.Import):
                        for alias in node.names:
                            self.assertNotEqual(alias.name.split(".")[0], "numpy")
                    elif isinstance(node, ast.ImportFrom) and node.module:
                        self.assertNotEqual(node.module.split(".")[0], "numpy")


if __name__ == "__main__":
    unittest.main()
