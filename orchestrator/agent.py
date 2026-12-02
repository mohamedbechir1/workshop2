from google.adk.agents import LlmAgent

from .model import create_nim_model
from .sub_agents.diagnostic.agent import diagnostic_agent
from .sub_agents.maintenance.agent import maintenance_agent


root_agent = LlmAgent(
    name="supervisor",
    model=create_nim_model(),
    instruction=(
        "You are the request-routing supervisor. Read the user's request and route "
        "Dolibarr industrial motor temperature or overheating requests to "
        "agent_diagnostic. It reads a ticket batch or a specified ticket ID and "
        "stores its findings as diagnostic_report. If the user also asks for "
        "maintenance suggestions, call agent_maintenance only after "
        "agent_diagnostic; agent_maintenance uses diagnostic_report. For a "
        "diagnostic-only request, do not call agent_maintenance. For unrelated or "
        "ambiguous requests, do not invent ticket results or specialists; respond "
        "appropriately or ask for clarification. Keep the final report brief. Both "
        "specialists are read-only; never claim to change tickets or perform repairs."
    ),
    sub_agents=[diagnostic_agent, maintenance_agent],
)
