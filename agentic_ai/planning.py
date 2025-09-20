from typing import List, Dict, Any

class Planner:
    def __init__(self):
        pass

    def decompose(self, intent: str) -> List[Dict[str, Any]]:
        if intent == "schedule_meeting":
            return [
                {"task": "check_availability"},
                {"task": "select_slot"},
                {"task": "create_calendar_event"}
            ]
        return [{"task": "request_clarification"}]

    def sequence(self, tasks: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        return tasks
