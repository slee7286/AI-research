"""Keep the implementation dependency graph acyclic, including local imports."""

import ast
import unittest
from graphlib import TopologicalSorter
from pathlib import Path


class Dependencies(unittest.TestCase):
    def test_tools_have_no_back_edges(self) -> None:
        tools = Path(__file__).resolve().parents[1] / 'research/tools'
        modules = {path.stem: path for path in tools.glob('*.py')}
        graph: TopologicalSorter[str] = TopologicalSorter()
        for name, path in modules.items():
            for node in ast.walk(ast.parse(path.read_text())):
                if isinstance(node, ast.ImportFrom) and node.level:
                    imports = {node.module} if node.module else {alias.name for alias in node.names}
                    graph.add(name, *(item for item in imports if item in modules))
        graph.prepare()
