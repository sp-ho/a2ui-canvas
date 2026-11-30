# OOTO-Buddy - A2UI Multi-Tab Canvas Agent

OOTO-Buddy is a demonstration AI agent built with FastAPI, A2A, and A2UI v0.9. It demonstrates how an AI agent can dynamically generate interactive user interfaces instead of returning only plain-text responses.

The project currently supports a multi-tab Canvas experience in Google Gemini Enterprise, including an Out-of-Office Planner and a Flight Information Card.

The backend is deployed on Google Cloud Run and exposes an A2A-compatible interface with A2UI payloads.

The architecture is designed to be extensible: A2UI can be used with standalone frontend applications and integrated with agent orchestration frameworks such as LangGraph, Gemini Enterprise app etc.

### A2UI canvas
![a2ui](docs/img/a2ui_canvas_1.png)

### OOTO-Buddy tab
![a2ui](docs/img/a2ui_canvas_2.png)

### OOO confirmed
![a2ui](docs/img/a2ui_canvas_3.png)

### Material flight card 
![a2ui](docs/img/a2ui_canvas_4.png)


## Features

- **A2A Agent Card** exposed at `/.well-known/agent-card.json`.
- **A2A JSON-RPC endpoint** exposed at `/`, `/a2a`, and `/message/send`.
- **A2UI v0.9** responses using the Gemini Enterprise composite component catalog.
- **Multi-tab Canvas launcher** with separate demo surfaces.
- **Out-of-Office Planner** featuring:
  - Start and end date fields.
  - Coverage-contact selector.
  - Editable auto-response message.
  - Regenerate Draft action.
  - Confirmation view.
- **Material Flight Card** demonstrating another A2UI surface.
- **Cloud Run deployment** using the container-provided `PORT` environment variable.
- **Framework-independent UI concept**: Can be extended to support standalone applications using an A2UI-compatible renderer.

The launcher also includes a Forms & Inputs entry as a demo placeholder; its complete interaction flow is not yet implemented.

## Current architecture - Gemini Enterprise

```text
                         User
                          |
                          v
                 Gemini Enterprise
                  Custom A2A Agent
                          |
                  A2A / JSON-RPC
                          |
                          v
                 Google Cloud Run
                  FastAPI application
                          |
             +------------+-------------+
             |            |             |
             v            v             v
        Agent Card    Request       A2UI payload
        endpoint      handler       generation
             |            |             |
             |      Parse user text     |
             |      and userAction      |
             |            |             |
             |      Select workflow     |
             |       /      \           |
             |      v        v          |
             |    OOO      Flight       |
             |   planner    card        |
             |      |        |          |
             +------+--------+----------+
                          |
                  A2A response message
              text + application/json+a2ui
                          |
                          v
                 Gemini Enterprise
                 renders Canvas UI
```

## Extended architecture - LangGraph + A2UI

A2UI can be combined with LangGraph to separate agent orchestration from UI generation.

```text
+-----------------------------+
|        Frontend             |
|                             |
| Gemini Enterprise / Angular |
| A2UI Component Renderer     |
+--------------+--------------+
               |
               | User prompts / UI actions
               |
+--------------v--------------+
|        FastAPI              |
|        API Layer            |
+--------------+--------------+
               |
               v
+-----------------------------+
|        LangGraph            |
|                             |
|  Planner Node               |
|  Tool Execution Node        |
|  Response Node              |
|  A2UI Generation Node       |
|                             |
|  State Management           |
|  Conditional Routing        |
|  Human-in-the-loop          |
+--------------+--------------+
               |
               v
+-----------------------------+
|        Agent Services       |
|                             |
| Out-of-Office Planner       |
| Flight Information          |
| External APIs and Tools     |
+-----------------------------+
```

## Portable architecture - Standalone frontend

Extended architecture — LangGraph + A2UI

A2UI can be combined with LangGraph to separate agent orchestration from UI generation.

```text
+-----------------------------+
|        Frontend             |
|                             |
| Gemini Enterprise / Angular |
| A2UI Component Renderer     |
+--------------+--------------+
               |
               | User prompts / UI actions
               |
+--------------v--------------+
|        FastAPI              |
|        API Layer            |
+--------------+--------------+
               |
               v
+-----------------------------+
|        LangGraph            |
|                             |
|  Planner Node               |
|  Tool Execution Node        |
|  Response Node              |
|  A2UI Generation Node       |
|                             |
|  State Management           |
|  Conditional Routing        |
|  Human-in-the-loop          |
+--------------+--------------+
               |
               v
+-----------------------------+
|        Agent Services       |
|                             |
| Out-of-Office Planner       |
| Flight Information          |
| External APIs and Tools     |
+-----------------------------+
```

## Portable architecture — Standalone frontend

The same FastAPI backend can potentially serve multiple frontend applications.

```text
Angular Frontend
       |
       | A2A / REST / WebSocket
       |
FastAPI Backend
       |
       v
A2UI Payload Generation
       |
       v
Angular A2UI Renderer

       Same backend can also serve

Gemini Enterprise
       |
       v
A2A Integration
       |
       v
A2UI Canvas Renderer
```

### Protocol and catalog

The Agent Card advertises:

- A2A protocol version: `0.3.0`
- Preferred transport: `JSONRPC`
- A2UI extension: `https://a2ui.org/a2a-extension/a2ui/v0.9`
- Gemini Enterprise composite catalog:
  `https://www.gstatic.com/vertexaisearch/a2ui/v0_9/gemini_enterprise_composite_catalog.json`
- Input/output modes: `text/plain` and `application/json+a2ui`

The OOO template generates A2UI v0.9 messages such as `deleteSurface`, `createSurface`, `updateComponents`, and `updateDataModel`.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Backend development |
| FastAPI | HTTP API and request handling |
| A2A Protocol | Agent-to-agent communication |
| A2UI v0.9 | Declarative interactive UI |
| Gemini Enterprise | Agent client and Canvas rendering |
| Google Cloud Run | Serverless container deployment |
| Docker | Application containerization |
| Artifact Registry | Container image storage |

## Project Structure

```text
.
├── main.py             # FastAPI app, Agent Card, A2A JSON-RPC handler
├── demo_template.py    # Canvas launcher and OOO Planner A2UI templates
├── Dockerfile          # Container build instructions
├── requirements.txt    # Python dependencies
└── README.md
```

The module name in the current `main.py` import is `demo_template.py`:

```python
from demo_template import (
    COMPOSITE_CATALOG_ID,
    get_demo_menu_payload,
    get_ooto_canvas_payload,
)
```

## Requirements

- Python 3.12 or a compatible version supported by your dependencies.
- pip and a virtual environment.
- Docker, if building the container locally.
- A Google Cloud project with billing enabled.
- Cloud Build, Artifact Registry, and Cloud Run permissions.
- Access to a Gemini Enterprise application where custom A2A agents can be registered.

## Local Development

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
```

Replace the URL with your repository URL.

### 2. Create and activate a virtual environment

**Windows PowerShell**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure the service URL

The application defaults to:

```text
http://localhost:8080
```

The `AGENT_URL` environment variable controls the URL advertised in the Agent Card.

**Windows PowerShell**

```powershell
$env:AGENT_URL = "http://localhost:8080"
```

**macOS / Linux**

```bash
export AGENT_URL="http://localhost:8080"
```

### 5. Start the server

```bash
python main.py
```

The service listens on port `8080` by default.

Check the Agent Card in another terminal:

```bash
curl http://localhost:8080/.well-known/agent-card.json
```

The root endpoint is an A2A JSON-RPC endpoint. Opening `/` in a browser is not a functional UI or health check.

## Configuration

| Variable | Default | Purpose |
|---|---|---|
| `PORT` | `8080` | Port used by the FastAPI/Uvicorn server. Cloud Run supplies this value at runtime. |
| `AGENT_URL` | `http://localhost:8080` | Base URL advertised in the Agent Card. Set this to the deployed Cloud Run HTTPS URL. |

Do not store credentials, API keys, or other secrets in source code or in the container image.

## Deploy to Google Cloud Run

The following is an example deployment workflow. Replace the placeholders with your own Google Cloud project and repository details.

### 1. Set the project and region

```bash
gcloud config set project YOUR_PROJECT_ID
```

Choose a region:

```bash
REGION=us-central1
```

### 2. Deploy the Cloud Run service

```bash
gcloud run deploy SERVICE-NAME --source . --region us-central1 --no-allow-unauthenticated  
```

### 3. Verify the deployed Agent Card

```bash
curl https://YOUR_CLOUD_RUN_SERVICE_URL/.well-known/agent-card.json
```

## Register in Gemini Enterprise

The exact menu labels and screens may differ depending on the Gemini Enterprise edition and product updates.

1. Deploy OOTO-Buddy to Cloud Run.
2. Copy the Cloud Run HTTPS service URL.
3. Verify that the Agent Card is reachable:

   ```text
   https://YOUR_CLOUD_RUN_SERVICE_URL/.well-known/agent-card.json
   ```

4. Open the Gemini Enterprise app's custom-agent/A2A agent management workflow.
5. Register the Cloud Run service as an A2A agent using the endpoint requested by the registration UI.
6. Confirm that Gemini Enterprise can discover the Agent Card and its A2UI v0.9 extension.
7. Save the registration and test the agent in the app.

### Example prompts

- `what can you do?`
- `set up my out of office.`
- `show me the Material flight status card.`

## How the Interaction Works

### 1. Canvas Launcher

The `get_demo_menu_payload()` function creates the main launcher surface. Its buttons emit action events with names such as `open_tab_ooto` and `open_tab_flight`.

### 2. Out-of-Office Planner

The `get_ooto_canvas_payload()` function builds the OOO planner surface and its initial data model.

The form binds its fields to paths such as:

```text
/form/startDate
/form/endDate
/form/coverageContact
/form/draftMessage
```

A2UI action events send the current form values back to the agent through their event context.

### 3. Regenerate Draft

When the backend receives the `regenerate_draft` action, it generates a sample replacement message and returns an update for the OOO surface.

### 4. Confirm

When the backend receives `submit_ooo`, it returns a confirmation view containing the selected dates, coverage contact, and draft message.

**Important:** The confirmation is currently a UI demonstration only. It does not create a real out-of-office schedule or activate any Google Workspace setting.

### 5. Flight Card

The flight-card workflow generates a separate A2UI surface with sample flight information. The displayed flight details are static demo content, not live flight data.

## Troubleshooting

| Symptom | What to check |
|---|---|
| Agent Card cannot be loaded | Verify the Cloud Run URL, service access settings, and `AGENT_URL`. |
| Agent is registered but no Canvas surface appears | Inspect the A2A response parts, `application/json+a2ui` metadata, A2UI extension, and catalog ID. |
| A2UI component validation fails | Compare each component's properties with the Gemini Enterprise composite catalog. Check the component ID and reported JSON path. |
| `MaterialInput` reports an unrecognized `text` key | Use `label` for the input label. Rebuild and redeploy the container after changing the source. |
| Button action does not update the form | Inspect incoming `message.parts[].data` and verify the `userAction`/`action` name, `surfaceId`, and event context. |
| Python cannot import the template module | Confirm that `demo_template.py` exists beside `main.py` and is copied into the container image. |
| Cloud Build reports a missing file | Check the Docker build context, `.dockerignore`, and Dockerfile `COPY` instructions. |
| Artifact Registry upload is denied | Check that the identity running Cloud Build has the required Artifact Registry permissions on the target repository. |
| Agent Card advertises localhost after deployment | Set `AGENT_URL` to the actual Cloud Run HTTPS URL and update the Cloud Run service. |

## Current Limitations

- OOO dates and contacts use demonstration defaults.
- The coverage-contact list is hard-coded.
- Regenerate Draft returns sample text; it is not connected to an LLM.
- Confirm displays a confirmation surface but does not persist a plan or activate Google Workspace settings.
- The Flight Card uses static sample data.
- The Forms & Inputs launcher entry is not yet connected to a complete backend workflow.
- Authentication, authorization, persistence, audit logging, and production-grade validation are not implemented as a complete production workflow.

## Future Enhancements

- Add input validation, including date-range validation and required-field checks.
- Add automated tests for the Agent Card, JSON-RPC handler, payload generation, and action handling.
- Persist OOO requests and confirmation status in a database.
- Integrate Gmail vacation responder, Google Calendar, and Google Chat APIs with appropriate user authorization.
- Replace hard-coded contacts with a directory-backed contact lookup.
- Add structured logs, request validation, and clearer error responses.
- Implement the Forms & Inputs demo.
- Build a standalone Angular frontend that communicates with the same A2A backend and renders compatible A2UI surfaces.

