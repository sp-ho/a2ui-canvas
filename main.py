"""FastAPI A2A / A2UI Server for OOTO-Buddy"""

import os
import uuid
from typing import Any, Dict
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from demo_template import COMPOSITE_CATALOG_ID, get_demo_menu_payload, get_ooto_canvas_payload

app = FastAPI(title="A2UI Dynamic Canvas Tool")

PORT = int(os.environ.get("PORT", 8080))
SERVICE_URL = os.environ.get("AGENT_URL", "http://localhost:8080")


@app.get("/.well-known/agent-card.json")
async def get_agent_card():
    """Return the A2A AgentCard."""
    return {
        "protocolVersion": "0.3.0",
        "name": "A2UI v0.9 Canvas",
        "description": "Multi-tab Canvas assistant in Gemini Enterprise",
        "url": SERVICE_URL,
        "version": "1.0.0",
        "preferredTransport": "JSONRPC",
        "capabilities": {
            "streaming": False,
            "extensions": [{
                "uri": "https://a2ui.org/a2a-extension/a2ui/v0.9",
                "description": "Ability to render A2UI v0.9 surfaces and Canvas",
                "required": False,
                "params": {"supportedCatalogIds": [COMPOSITE_CATALOG_ID]},
            }],
        },
        "skills": [{
            "id": "canvas_demo",
            "name": "Dynamic Canvas Tabs",
            "description": (
                "Demonstrates muti-tab Canvas surfaces in Gemini Enterprise."
            ),
            "tags": ["demo", "a2ui", "canvas", "tabs"],
            "examples": [
                "What can you do?",
                "Set up out of office",
                "Show me the Material flight status card",
            ],
        }],
        "defaultInputModes": ["text/plain", "application/json+a2ui"],
        "defaultOutputModes": ["text/plain", "application/json+a2ui"],
    }

def get_flight_card_payload(surface_id: str) -> list[dict]:
    """Constructs the inline OS 87 Flight Card demo in the chat column."""
    return [
        {
            "version": "v0.9",
            "createSurface": {
                "surfaceId": surface_id,
                "catalogId": COMPOSITE_CATALOG_ID,
            },
        },
        {
            "version": "v0.9",
            "updateComponents": {
                "surfaceId": surface_id,
                "components": [
                    {
                        "id": "root",
                        "component": "MaterialCard",
                        "appearance": "outlined",
                        "children": ["flight_col"],
                    },
                    {
                        "id": "flight_col",
                        "component": "MaterialColumn",
                        "style": {"gap": "8px", "padding": "16px"},
                        "children": [
                            "flight_title",
                            "flight_route",
                            "flight_details_row",
                        ],
                    },
                    {
                        "id": "flight_title",
                        "component": "MaterialText",
                        "text": "OS 87 - Vienna to NY",
                        "usageHint": "h3",
                    },
                    {
                        "id": "flight_route",
                        "component": "MaterialText",
                        "text": "VIE -> JFK",
                        "usageHint": "h2",
                    },
                    {
                        "id": "flight_details_row",
                        "component": "MaterialRow",
                        "justify": "spaceBetween",
                        "children": [
                            "flight_dep",
                            "flight_status",
                            "flight_arr",
                        ],
                    },
                    {
                        "id": "flight_dep",
                        "component": "MaterialText",
                        "text": "Departs: **10:15 AM**",
                        "usageHint": "body1",
                    },
                    {
                        "id": "flight_status",
                        "component": "MaterialText",
                        "text": "Status: **On Time**",
                        "usageHint": "body1",
                    },
                    {
                        "id": "flight_arr",
                        "component": "MaterialText",
                        "text": "Arrives: **2:30 PM**",
                        "usageHint": "body1",
                    },
                ],
            },
        },           
    ]

@app.post("/")
@app.post("/a2a")
@app.post("/message/send")
async def handle_a2a_rpc(request: Request):
    body: Dict[str, Any] = await request.json()
    rpc_id = body.get("id", 1)
    params = body.get("params", {})
    message = params.get("message", {})
    parts = message.get("parts", [])

    # 1. Extract contactId and messageId
    context_id = message.get("contextId", "default-context")
    incoming_msg_id = message.get("messageId", str(uuid.uuid4()))
    response_msg_id = f"resp-{incoming_msg_id}"

    # 2. Extract action payload from inbound parts
    user_text = ""
    user_action = None
    action_surface_id = None
    
    for part in parts:
        if "text" in part:
            user_text += part["text"].lower() + " "
        if "data" in part and isinstance(part["data"], dict):
            user_action = (
                part["data"].get("userAction")
                or part["data"].get("action")
            )

    if user_action:
        action_surface_id = user_action.get("surfaceId")

    action_name = user_action.get("name", "") if user_action else ""
    event_ctx = user_action.get("context", {}) if user_action else {}

    # If action context carries an echoed prompt, incorporate it into user_text
    if "prompt" in event_ctx:
        user_text += " " + str(event_ctx["prompt"]).lower()

    reply_text = ""
    a2ui_messages = []

    # ----------------------------------------------------------------------------
    # 1. "What can you do?" -> Open the "All Demos" Tab in Canvas
    # ----------------------------------------------------------------------------
    if (
        "what can you do" in user_text
        or "what can you demo" in user_text
        or "help" in user_text
    ):
        reply_text = "I've opened the 'All Tools' tab in the side panel."
        a2ui_messages = get_demo_menu_payload(surface_id="demo_menu_panel")

    # ----------------------------------------------------------------------------
    # 2. Open / Interact wirh the OOTO Planner Tab
    # ----------------------------------------------------------------------------
    elif (
        action_name in ("open_tab_ooto", "run_demo_ooto", "regenerate_draft", "submit_ooo")
        or "out of office" in user_text
        or "ooto" in user_text
    ):
        is_in_place_update = bool(action_surface_id == "ooto_planner_panel")
        ooto_surface_id = "ooto_planner_panel"

        start_date = event_ctx.get("startDate", "2026-12-14")
        end_date = event_ctx.get("endDate", "2026-12-23")
        contact = event_ctx.get("coverageContact", "sarah_jenkins")
        draft_text = event_ctx.get(
            "draftMessage",
            "Hi, I am currently out of office with no access to email. "
            "For urgent matters, please contact Sarah Jenkins (sarahj@example.com)"
        )
        is_confirmed = False
    
        if action_name == "regenerate_draft":
            draft_text = (
                "Greetings! I am away on vacation. During my absence, "
                "Sarah Jenkins is covering all critical escalations. Thanks!"
            )
            reply_text = (
                "I've regenerated your auto-reply draft in the Out-of-Office tab:"
            )

        elif action_name == "submit_ooo":
            is_confirmed = True
            reply_text = (
                "✅ Your Out-of-Office plan has been confirmed and activated across"
                " your workspace!"
            )

        else:
            reply_text = "I've opened the Out-of-Office Planner in a new side-panel tab."

        a2ui_messages = get_ooto_canvas_payload(
            surface_id=ooto_surface_id,
            start_date=start_date,
            end_date=end_date,
            contact=contact,
            draft_msg=draft_text,
            is_confirmed=is_confirmed,
            is_update=is_in_place_update,
        )

    # ----------------------------------------------------------------------------
    # 3. Material Flight Card Demo
    # ----------------------------------------------------------------------------

    elif (
        action_name in ("open_tab_flight", "run_demo_flight")
        or "flight" in user_text
        or "gallery" in user_text
    ):
        reply_text = "Here is the Material flight status card demonstration:"
        a2ui_messages = get_flight_card_payload(
            surface_id=f"flight_{incoming_msg_id[:8]}"
        )

    # ----------------------------------------------------------------------------
    # Fallback
    # ----------------------------------------------------------------------------
    else:
        reply_text = "Ask me 'what can you do?' to open the demo workspace."

    # Assemble A2A DataParts
    response_parts = [{"kind": "text", "text": reply_text}]
    for msg in a2ui_messages:
        response_parts.append({
            "kind": "data",
            "data": msg,
            "metadata": {"mimeType": "application/json+a2ui"},
        })

    return JSONResponse({
        "jsonrpc": "2.0",
        "id": rpc_id,
        "result": {
            "kind": "message",
            "messageId": response_msg_id,
            "contextId": context_id,
            "role": "agent",
            "parts": response_parts,
        },
    })

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=PORT)