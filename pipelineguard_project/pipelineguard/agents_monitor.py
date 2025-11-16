
from google.adk.agents import Agent
from google.adk.tools import FunctionTool

from .tools_pipeline import get_pipeline_status, get_pipeline_logs


monitor_agent = Agent(
    model="gemini-2.0-flash",
    name="monitor_agent",
    description="Monitors synthetic pipeline runs and logs.",
    instruction=(
        "Given a pipeline name or run id, use tools to get status/logs "
        "and summarize issues in plain English, including likely impact "
        "and a suggested next step."
    ),
    tools=[
        FunctionTool(get_pipeline_status),
        FunctionTool(get_pipeline_logs),
    ],
)
