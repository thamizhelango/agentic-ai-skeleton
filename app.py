from agentic_ai.perception import Perception
from agentic_ai.memory import Memory
from agentic_ai.reasoning import Reasoner
from agentic_ai.planning import Planner
from agentic_ai.action_execution import ActionExecutor

def run_demo():
    perception = Perception()
    memory = Memory()
    reasoner = Reasoner(memory)
    planner = Planner()
    executor = ActionExecutor()

    obs = perception.sense()
    state = perception.assess_state(obs)
    print("[PERCEPTION] state:", state)

    memory.store_episode({"obs": obs})
    
    analysis = reasoner.analyze(state)
    print("[REASONING] analysis:", analysis)

    tasks = planner.decompose(analysis["intent"])
    seq = planner.sequence(tasks)
    print("[PLANNING] sequence:", seq)

    results = []
    for t in seq:
        task_name = t["task"]
        mapping = {
            "check_availability": ("check_calendar", {}),
            "select_slot": ("propose_time", {}),
            "create_calendar_event": ("create_event", {})
        }
        action, args = mapping.get(task_name, ("clarify", {}))
        r = executor.execute(action, args)
        print(f"[ACTION] {action} -> {r}")
        results.append(r)
        memory.store_episode({"task": task_name, "result": r})

    print("[FINAL] memory episodic:", memory.episodic)

if __name__ == "__main__":
    run_demo()
