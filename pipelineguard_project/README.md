
# PipelineGuard (Minimal Version)

This is a minimal version of **PipelineGuard**, a small multi-agent system
using the Google Agent Development Kit (ADK). It is designed so you can
run it locally, push to GitHub, and attach it as your code submission for
the *Agents Intensive - Capstone Project*.

## What it does

- Defines a **root agent** (`pipelineguard_root`).
- Uses a **monitor sub-agent** that is exposed via `AgentTool`.
- Uses **custom tools** (`get_pipeline_status`, `get_pipeline_logs`) to read
  synthetic pipeline run metadata and log files from the `data/` folder.
- Lets you ask questions like:
  - "What happened in pipeline `nightly_snowflake_load`?"
  - "Show me details for run_002."

This is intentionally small and simple so you can understand it, extend it,
and describe it clearly in your Kaggle writeup.

## Project structure

```text
pipelineguard_project/
  main.py
  requirements.txt
  .env.example
  pipelineguard/
    __init__.py
    agent.py
    agents_monitor.py
    tools_pipeline.py
  data/
    sample_runs.json
    sample_logs/
      run_001.log
      run_002.log
```

## Setup & Run (locally)

1. Create and activate a virtual environment (optional but recommended):

   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file by copying `.env.example` and setting your key:

   ```bash
   cp .env.example .env
   # then edit .env and put your real GOOGLE_API_KEY value
   ```

4. Run the CLI:

   ```bash
   python main.py
   ```

   Then type a question such as:

   - `What is the status of pipeline nightly_snowflake_load?`
   - `Check logs for run_002`

## Next steps (for your capstone)

For the competition, you can extend this project by:

- Adding more agents (e.g. diagnostic_agent, optimizer_agent).
- Adding more tools (e.g. a simple cost calculator or error classifier).
- Adding a small memory/json file that stores past incidents.
- Describing your architecture and choices in the Kaggle writeup.

This minimal project is a valid starting point that already demonstrates:
- Use of Gemini via ADK
- A root agent that calls a sub-agent via `AgentTool`
- Custom Python tools wrapped with `FunctionTool`
```
