"""
ID-Networkers Combined Lab 3 — The Command Center
===================================================
FastAPI application with two intentional vulnerability sinks:

  Phase 1 >>  Server-Side Template Injection  (SSTI -> Application RCE)
  Phase 2 >>  OS Command Injection             (Ping Utility -> OS RCE)

[!] This application is *intentionally* vulnerable for training purposes.
    NEVER deploy this in a production environment.
"""

import os

from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from jinja2 import Environment, FileSystemLoader, Template

# ─── Application Setup ───────────────────────────────────────────────────────

app = FastAPI(
    title="ID-Networkers Command Center",
    docs_url=None,
    redoc_url=None,
    openapi_url=None,
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
jinja_env = Environment(
    loader=FileSystemLoader(os.path.join(BASE_DIR, "templates")),
    autoescape=True,
)

# ─── Sensitive Configuration (discoverable via SSTI) ─────────────────────────
# These values sit in the process environment so an attacker who achieves
# SSTI can read them through Python's `os.environ`.

APP_CONFIG = {
    "app_name": "ID-Networkers Command Center",
    "version": "3.0.1-internal",
    "debug_tools": {
        "network_utility": "/internal-debug-7788",
        "status": "ACTIVE",
    },
}

os.environ["INTERNAL_DEBUG_URL"] = "/internal-debug-7788"
os.environ["APP_SECRET_KEY"] = "n3tw0rk3rs-s3cr3t-k3y-2026"


# ═══════════════════════════════════════════════════════════════════════════════
#  PHASE 1 — User Profile Customizer  (SSTI Sink)
# ═══════════════════════════════════════════════════════════════════════════════

@app.get("/", response_class=HTMLResponse)
async def index():
    """Render the main profile customizer page."""
    tpl = jinja_env.get_template("index.html")
    return tpl.render(greeting_result=None, user_input="")


@app.post("/profile-greeting", response_class=HTMLResponse)
async def profile_greeting(greeting: str = Form(...)):
    """VULNERABLE — Server-Side Template Injection (SSTI).

    User input is passed *directly* into ``jinja2.Template()`` and rendered
    without any sandboxing or sanitisation.  An attacker can inject Jinja2
    template expressions to execute arbitrary Python code on the server.
    """
    try:
        # [!] INSECURE: user input used as a raw Jinja2 template
        user_template = Template(greeting)
        result = user_template.render(name="Operator")
    except Exception as exc:
        result = f"[TEMPLATE ERROR] {exc}"

    tpl = jinja_env.get_template("index.html")
    return tpl.render(greeting_result=result, user_input=greeting)


# ═══════════════════════════════════════════════════════════════════════════════
#  PHASE 2 — Internal Debug Tool  (Command Injection Sink)
# ═══════════════════════════════════════════════════════════════════════════════

@app.get("/internal-debug-7788", response_class=HTMLResponse)
async def debug_tool():
    """Render the hidden internal network diagnostic page."""
    tpl = jinja_env.get_template("debug.html")
    return tpl.render(ping_result=None, user_input="")


@app.post("/internal-debug-7788", response_class=HTMLResponse)
async def debug_ping(target: str = Form(...)):
    """VULNERABLE — OS Command Injection.

    User input is interpolated directly into a shell command executed via
    ``os.popen()`` with **no** sanitisation.  An attacker can append shell
    metacharacters (``;``, ``&&``, ``|``) to run arbitrary OS commands.
    """
    try:
        # [!] INSECURE: unsanitised user input in a shell command
        cmd = f"ping -c 4 {target}"
        output = os.popen(cmd).read()
    except Exception as exc:
        output = f"[EXEC ERROR] {exc}"

    tpl = jinja_env.get_template("debug.html")
    return tpl.render(ping_result=output, user_input=target)
