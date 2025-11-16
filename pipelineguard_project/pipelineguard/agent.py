
from google.adk.agents import Agent
from google.adk.tools.agent_tool import AgentTool

from .agents_monitor import monitor_agent


root_agent = Agent(
    model="gemini-2.0-flash",
    name="pipelineguard_root",
    description="Coordinator agent for PipelineGuard.",
    instruction=(
        "You help users understand and debug synthetic data pipeline issues.\n"
        "- If they ask about recent pipeline runs, failures, latency or cost, "
        "delegate to the monitor agent via its tool.\n"
        "- Otherwise, answer directly with best-effort guidance.\n"
        "Be concise and clearly list: status, likely cause, and next steps."
    ),
    tools=[
        AgentTool(agent=monitor_agent),
    ],
)
