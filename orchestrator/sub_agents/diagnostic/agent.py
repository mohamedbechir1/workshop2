import inspect

from google.adk.agents import LlmAgent

from ...model import create_nim_model
from .prompt import INSTRUCTION
from .tools import get_ticket, read_tickets


_single_turn_mode = (
    {"mode": "single_turn"}
    if "mode" in inspect.signature(LlmAgent).parameters
    else {}
)

diagnostic_agent = LlmAgent(
    name="agent_diagnostic",
    description="Reads Dolibarr motor temperature tickets and gives brief diagnostics.",
    model=create_nim_model(),
    instruction=INSTRUCTION,
    tools=[read_tickets, get_ticket],
    output_key="diagnostic_report",
    **_single_turn_mode,
)
