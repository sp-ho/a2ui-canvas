"""A2UI v0.9 Declarative Templates for Side-Panel Canavas Demos."""

COMPOSITE_CATALOG_ID = (
    "https://www.gstatic.com/vertexaisearch/a2ui/v0_9/gemini_enterprise_composite_catalog.json"
)

def get_demo_menu_payload(surface_id: str = "demo_menu_panel") -> list[dict]:
    """Constructs the primary 'All Demos' launcher tab in the Canvas side panel.

    Emits deleteSurface first to ensure idempotent replay and prevent 'Surface already exist' errors on session reload."""

    demos = [
        (
            "📅 Out-of_office Planner",
            "ooto",
            "I need to set up my Out of Office for next month.",
        ),
        (
            "✈️ Material Flight Card",
            "flight",
            "Show me the Material flight status card.",
        ),
        (
            "📝 Forms & Inputs",
            "forms",
            "Show me the Forms & Inputs demo.",
        ),
    ]

    components = [
        {
            "id": "root",
            "component": "Canvas",
            "cardTitle": "All Tools",
            "cardDescription": "A2UI v0.9 Component Gallery",
            "cardIcon": "widgets",
            "autoOpen": True,
            "children": ["menu_col"],
        },
        {
            "id": "menu_col",
            "component": "MaterialColumn",
            "justify": "start",
            "align": "stretch",
            "style": {"gap": "12px", "padding": "16px"},
            "children": [
                "menu_header",
                "menu_desc",
                *[f"btn_{key}" for _, key, _ in demos],
            ],
        },
        {
            "id": "menu_header",
            "component": "MaterialText",
            "text": "A2UI v0.9 Tools",
            "usageHint": "h2",
        },
        {
            "id": "menu_desc",
            "component": "MaterialText",
            "text": "Click a tool beow to open it in a dedicated workspace tab:",
            "usageHint": "body1",
        },
    ]

    for label, key, prompt_text in demos:
        components.append({
            "id": f"btn_{key}",
            "component": "MaterialButton",
            "label": label,
            "appearance": "filled" if key == "ooto" else "outlined",
            "action": {
                "event": {
                    "name": f"open_tab_{key}",
                    "context": {"prompt": prompt_text},
                }
            },

        })

    return [
        # 1. Reset any stale surface registration on the client before creating
        {
            "version": "v0.9",
            "deleteSurface": {
                "surfaceId": surface_id,
            },
        },
        # 2. Re-create the surface cleanly
        {
            "version": "v0.9",
            "createSurface": {
                "surfaceId": surface_id,
                "catalogId": COMPOSITE_CATALOG_ID,
            },
        },
        # 3. Mount components
        {
            "version": "v0.9",
            "updateComponents": {
                "surfaceId": surface_id,
                "components": components,
            },
        },
    ]

def get_ooto_canvas_payload(
    surface_id: str = "ooto_planner_panel",
    start_date: str = "2026-12-14",
    end_date: str = "2026-12-23",
    contact: str = "sarah_jenkins",
    draft_msg: str = (
        "Hi, I am currently out of office with no access to email. "
        "For urgent matters, please contact Sarah Jenkins (sarahj@example.com)"
    ),
    is_confirmed: bool = False,
    is_update: bool = False,
) -> list[dict]:
    """Constructs the dedicated 'Out-of-Office' tab inside the Canvas side panel."""
    contact_options = [
        {"label": "Sarah Jenkins (Staff Eng Lead)", "value": "sarah_jenkins"},
        {"label": "Dave Miller (Lead Product Manager)", "value": "dave_miller"},
        {"label": "Elena Rostova (Engineering Manager)", "value": "elena_rostova"},
    ]
    contact_display = {
        "sarah_jenkins": "Sarah Jenkins",
        "dave_miller": "Dave Miller",
        "elena_rostova": "Elena Rostova",
    }.get(contact, contact)

    if is_confirmed:
        content_components = [
            {
                "id": "ooto_col",
                "component": "MaterialColumn",
                "style": {"gap": "12px", "padding": "16px"},
                "children": [
                    "confirm_header",
                    "confirm_dates",
                    "confirm_contact",
                    "confirm_msg_label",
                    "confirm_msg_body",
                ],
            },
            {
                "id": "confirm_header",
                "component": "MaterialText",
                "text": "✅ Out-of-Office Scheduled & Active",
                "usageHint": "h2",
            },
            {
                "id": "confirm_dates",
                "component": "MaterialText",
                "text": f"📆 **Dates:** {start_date} to {end_date}",
                "usageHint": "body1",
            },
            {
                "id": "confirm_contact",
                "component": "MaterialText",
                "text": f"👤 **Coverage Contact:** {contact_display}",
                "usageHint": "body1",
            },
            {
                "id": "confirm_msg_label",
                "component": "MaterialText",
                "text": "📝 **Auto-Responder Draft:**",
                "usageHint": "subtitle2",
            },
            {
                "id": "confirm_msg_body",
                "component": "MaterialText",
                "text": f"> {draft_msg}",
                "usageHint": "body2",
            },
        ]
    else:
        # Render the interactive planner form
        content_components = [
            {
                "id": "ooto_col",
                "component": "MaterialColumn",
                "justify": "start",
                "align": "stretch",
                "style":  {"gap": "16px", "padding": "16px"},
                "children": [
                    "ooto_header",
                    "dates_rows",
                    "contact_select",
                    "draft_label",
                    "draft_input",
                    "actions_row",
                ],
            },
            {
                "id": "ooto_header",
                "component": "MaterialText",
                "text": "📆 Out-of_office & Coverage Planner",
                "usageHint": "h2",
            },
            {
                "id": "dates_rows",
                "component": "MaterialRow",
                "justify": "spaceBetween",
                "style":  {"gap": "12px"},
                "children": [
                    "start_date_picker",
                    "end_date_picker",
                ],
            },
            {
                "id": "start_date_picker",
                "component": "MaterialDatepicker",
                "label": "Start Date",
                "value":  {"path": "/form/startDate"},
                "weight": 1,
            },
            {
                "id": "end_date_picker",
                "component": "MaterialDatepicker",
                "label": "End Date",
                "value":  {"path": "/form/endDate"},
                "weight": 1,
            },
            {
                "id": "contact_select",
                "component": "MaterialSelect",
                "label": "Primary Converage Contact",
                "value":  {"path": "/form/coverageContact"},
                "options": contact_options,
            },
            {
                "id": "draft_label",
                "component": "MaterialText",
                "text": "Auto-response Preview:",
                "usageHint": "subtitle2",
            },
            {
                "id": "draft_input",
                "component": "MaterialInput",
                "label": "Auto-response Body",
                "placeholder": "Enter your out-of-office message",
                "value": {"path": "/form/draftMessage"},
                "type": "text",
            },
            {
                "id": "actions_row",
                "component": "MaterialRow",
                "justify": "spaceBetween",
                "align": "center",
                "children": [
                    "btn_regenerate",
                    "btn_confirm",
                ],
            },
            {
                "id": "btn_regenerate",
                "component": "MaterialButton",
                "label": "Regenerate Draft",
                "variant": "stroked",
                "action": {
                    "event": {
                        "name": "regenerate_draft",
                        "context": {
                            "startDate": {"path": "/form/startDate"},
                            "endDate": {"path": "/form/endDate"},
                            "coverageContact": {"path": "/form/coverageContact"},
                            "draftMessage": {"path": "/form/draftMessage"}
                        },
                    }
                },
            },
            {
                "id": "btn_confirm",
                "component": "MaterialButton",
                "label": "Confirm & Activate OOO",
                "appearance": "filled",
                "action": {
                    "event": {
                        "name": "submit_ooo",
                        "context": {
                            "startDate": {"path": "/form/startDate"},
                            "endDate": {"path": "/form/endDate"},
                            "coverageContact": {"path": "/form/coverageContact"},
                            "draftMessage": {"path": "/form/draftMessage"},
                        },
                    }
                },
            },
        ]

    components = [
        {
            "id": "root",
            "component": "Canvas",
            "cardTitle": "Out-of-Office",
            "cardDescription": "Schedule dates & coverage",
            "cardIcon": "event_available",
            "autoOpen": True,
            "children": ["ooto_col"],
        },
        *content_components,
    ]

    messages = []

    # 2. Only prepend createSurface if this is a brand-new surface
    if not is_update:
        messages.append({
            "version": "v0.9",
            "deleteSurface": {
                "surfaceId": surface_id,
            },
        })
        messages.append({
            "version": "v0.9",
            "createSurface": {
                "surfaceId": surface_id,
                "catalogId": COMPOSITE_CATALOG_ID,
            },
        })

    # 3. Always send updateComponents and updateDataModel
    messages.extend([
        {
            "version": "v0.9",
            "updateComponents": {
                "surfaceId": surface_id,
                "components": components,
            },
        },
        {
            "version": "v0.9",
            "updateDataModel": {
                "surfaceId": surface_id,
                "path": "/",
                "value": {
                    "form": {
                        "startDate": start_date,
                        "endDate": end_date,
                        "coverageContact": contact,
                        "draftMessage": draft_msg,
                    },
                    "isConfirmed": is_confirmed,
                },
            },
        }
    ])
    
    return messages
