from typing import Dict, Any, List

class Reasoner:
    def __init__(self, memory):
        self.memory = memory

    def analyze(self, state: Dict[str, Any]) -> Dict[str, Any]:
        intent = state.get("intent", "unknown")
        rationale = f"Detected intent: {intent}"
        self.memory.remember_working("last_intent", intent)
        return {"intent": intent, "rationale": rationale}

    def plan_candidates(self, analysis: Dict[str, Any]) -> List[Dict[str, Any]]:
        intent = analysis["intent"]
        if intent == "schedule_meeting":
            return [
                {"action": "check_calendar", "args": {}},
                {"action": "propose_time", "args": {}},
                {"action": "create_event", "args": {}}
            ]
        return [{"action": "clarify", "args": {}}]
