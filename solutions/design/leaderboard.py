"""Leaderboard.

Topic: Design
Entries: LeaderBoard: addScore, resetScore, topK
"""


class LeaderBoard:
    def __init__(self) -> None:
        self._leaderboard: dict[int, int] = {}

    def addScore(self, player_id: int, score: int) -> None:
        self._leaderboard[player_id] = self._leaderboard.get(player_id, 0) + score

    def resetScore(self, player_id: int) -> None:
        self._leaderboard.pop(player_id, None)

    def topK(self, k: int) -> int:
        return sum(sorted(self._leaderboard.values(), reverse=True)[:k])
