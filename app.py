# app.py
import llm_client
from fastapi import FastAPI, Request
from llm_client import invoke_llm
from logger import log_action
from automation import (
    list_files,
    move_to_trash,
    open_app,
    send_email,
    open_mobile_app,
    speak,
    open_url
)

app = FastAPI()

# Risk map: used to decide when Friday should ask for confirmation
# 0 = low risk, 1 = medium (confirmation often needed), 2 = high (always confirm)
risk_map = {
    "list_files": 0,
    "open_app": 0,
    "open_url": 0,
    "open_mobile_app": 0,
    "speak": 0,
    "move_to_trash": 2,
    "send_email": 1
}


@app.post("/invoke")
async def invoke(request: Request):
    """
    Main endpoint for invoking Friday.
    User sends { "user_input": "..."} and Friday decides whether to call a function or reply.
    """
    data = await request.json()
    user_input = data.get("user_input", "")

    log_action({"source": "user", "input": user_input})

    result = await invoke_llm(user_input)

    # If the LLM returned a function call, route it
    if result.get("action"):
        action = result["action"]
        name = action.get("name")
        args = action.get("args", {})

        # Check risk level for autonomy
        risk_level = risk_map.get(name, 1)  # default = medium risk
        if risk_level > 0:
            # Ask user for confirmation instead of executing
            return {
                "requires_confirmation": True,
                "action": action
            }

        return await execute_action(name, args)

    # Otherwise return normal text response
    return {"response": result.get("response", "No response")}


@app.post("/confirm")
async def confirm_action(request: Request):
    """
    Endpoint for confirming an action that required approval.
    Client sends back { "action": { "name": ..., "args": {...} } }
    """
    data = await request.json()
    action = data.get("action", {})
    name = action.get("name")
    args = action.get("args", {})
    return await execute_action(name, args)


async def execute_action(name: str, args: dict):
    """
    Execute supported automation functions by name.
    """
    if name == "list_files":
        return list_files(directory=args.get("directory", "."))
    elif name == "move_to_trash":
        return move_to_trash(paths=args.get("paths", []))
    elif name == "open_app":
        return open_app(app_name=args.get("app_name", ""))
    elif name == "send_email":
        return send_email(
            to=args.get("to"),
            subject=args.get("subject", "(no subject)"),
            body=args.get("body", "")
        )
    elif name == "open_mobile_app":
        return open_mobile_app(
            package=args.get("package"),
            activity=args.get("activity")
        )
    elif name == "speak":
        return speak(text=args.get("text", ""))
    elif name == "open_url":
        return open_url(url=args.get("url", ""))
    else:
        return {"success": False, "error": f"Unknown action: {name}"}
