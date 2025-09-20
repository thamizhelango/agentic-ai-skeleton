from typing import Any, Dict, List

class Memory:
    def __init__(self):
        self.working: Dict[str, Any] = {}
        self.episodic: List[Dict[str, Any]] = []
        self.semantic: Dict[str, Any] = {}

    def remember_working(self, key: str, value: Any):
        self.working[key] = value

    def recall_working(self, key: str):
        return self.working.get(key)

    def store_episode(self, episode: Dict[str, Any]):
        self.episodic.append(episode)

    def query_semantic(self, key: str):
        return self.semantic.get(key)

    def learn_semantic(self, key: str, value: Any):
        self.semantic[key] = value
