from agentic_ai.perception import Perception
from agentic_ai.memory import Memory
from agentic_ai.reasoning import Reasoner

def test_reasoning_sets_intent():
    p = Perception()
    obs = p.sense()
    state = p.assess_state(obs)
    m = Memory()
    r = Reasoner(m)
    analysis = r.analyze(state)
    assert "intent" in analysis
