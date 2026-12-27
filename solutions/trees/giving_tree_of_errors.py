"""Giving Tree of Errors.

Topic: Trees / Graphs
Validates a space-separated list of ``(parent,child)`` edges and returns either
an S-expression representation or the highest-priority error code (``E1``–``E5``).
"""


class GivingTreeOfError:
    def __init__(self) -> None:
        self.nodes: list[str] = []
        self.visited: dict[str, int] = {}

    def parseInput(self, raw_input: str | None = None):
        self.nodes = []
        self.visited = {}
        adjList: dict[str, list[str]] = {}
        tree = (raw_input if raw_input is not None else input()).split(" ")
        for edge in tree:
            if len(edge) != 5 or edge[0] != "(" or edge[4] != ")" or edge[2] != ",":
                return "E1"
            parent, child = edge[1], edge[3]
            if parent not in adjList:
                adjList[parent] = []
            if parent not in self.nodes:
                self.nodes.append(parent)
                self.visited[parent] = 0
            if child not in self.nodes:
                self.nodes.append(child)
                self.visited[child] = 0
            if child in adjList[parent]:
                return "E2"
            adjList[parent].append(child)
            if len(adjList[parent]) > 2:
                return "E3"
        return adjList

    def multipleRoots(self, adjList: dict[str, list[str]]) -> str:
        root = self.nodes[0]
        result = self.dfs(root, adjList, "")
        if 0 in self.visited.values():
            return "E4"
        return result

    def dfs(self, node: str, adjList: dict[str, list[str]], result: str) -> str:
        self.visited[node] = 1
        result += "(" + node
        if node in adjList:
            for n in adjList[node]:
                if self.visited[n] == 1:
                    return "E5"
                result = self.dfs(n, adjList, result)
        result += ")"
        return result
