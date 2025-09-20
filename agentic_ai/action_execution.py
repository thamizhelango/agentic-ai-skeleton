from typing import Dict, Any

class ActionExecutor:
    def __init__(self):
        pass

    def execute(self, action: str, args: Dict[str, Any]) -> Dict[str, Any]:
        if action == "check_calendar":
            return {"status": "ok", "free_slots": ["2025-09-21T15:00:00Z"]}
        if action == "propose_time":
            return {"status": "ok", "proposal": "2025-09-21T15:00:00Z"}
        if action == "create_event":
            return {"status": "ok", "event_id": "evt_12345"}
        if action == "clarify":
            return {"status": "need_clarification", "question": "When would you like it?"}
        return {"status": "unknown_action"}
