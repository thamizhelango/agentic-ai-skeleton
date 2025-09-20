from typing import Dict, Any

class Perception:
    def __init__(self):
        pass

    def sense(self) -> Dict[str, Any]:
        observations = {
            "time": "2025-09-20T19:00:00Z",
            "user_input": "Schedule a meeting for tomorrow 3pm",
            "system_load": 0.23,
            "calendar_free_slots": ["2025-09-21T15:00:00Z", "2025-09-21T16:00:00Z"]
        }
        return observations

    def assess_state(self, obs: Dict[str, Any]) -> Dict[str, Any]:
        state = {
            "is_busy": obs["system_load"] > 0.8,
            "intent": "schedule_meeting" if "meeting" in obs["user_input"].lower() else "unknown",
            "raw": obs
        }
        return state
