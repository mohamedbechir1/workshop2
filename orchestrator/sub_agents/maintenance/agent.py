import inspect

from google.adk.agents import LlmAgent

from ...model import create_nim_model
from .prompt import INSTRUCTION
from .tools import TOOLS


_single_turn_mode = (
    {"mode": "single_turn"}
    if "mode" in inspect.signature(LlmAgent).parameters
    else {}
)

maintenance_agent = LlmAgent(
    name="agent_maintenance",
    description="Turns a diagnostic report into brief, safety-conscious maintenance suggestions.",
    model=create_nim_model(),
    instruction=INSTRUCTION,
    tools=TOOLS,
    **_single_turn_mode,
)
