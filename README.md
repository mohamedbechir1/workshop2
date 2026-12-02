# Dolibarr Ticket Diagnostics Agent

A Google Agent Development Kit (ADK) supervisor that delegates Dolibarr ticket
lookups, read-only diagnostics for industrial motor temperature and overheating
tickets, and maintenance suggestions to specialist agents. Agents use NVIDIA NIM
through ADK's LiteLLM model connector.

## Configure

1. Create an NVIDIA API key at <https://build.nvidia.com/settings/api-keys>.
2. Replace `replace_with_your_nvidia_api_key` in the project `.env` file with
   your key. Do not commit the `.env` file.
3. Optionally change `NVIDIA_NIM_MODEL` in `.env` to another model available
   through your NVIDIA NIM account.
4. Set `DOLIBARR_API_URL` to your REST API base URL (ending in `/api/index.php`)
   and `DOLIBARR_API_KEY` to a Dolibarr user's API key. Keep the `.env` file
   private. The Dolibarr REST API module and Tickets API must be enabled.

## Run

From the project directory, create a virtual environment, install dependencies,
and start ADK's development UI using that environment:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\adk.exe web --host 127.0.0.1 --port 8000 orchestrator
```

Open the local URL printed by ADK and select the `orchestrator` agent.

## Project structure

- `orchestrator/agent.py` creates the supervisor and registers the diagnostic agent.
- `orchestrator/sub_agents/diagnostic/` reads Dolibarr tickets and produces a
  diagnostic report.
- `orchestrator/sub_agents/maintenance/` reads that report and returns brief,
  safety-conscious maintenance suggestions.
- `orchestrator/model.py` loads the NVIDIA NIM configuration shared by all agents.
