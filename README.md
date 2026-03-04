# ID-Networkers Combined Lab 3 -- The Command Center

> **Difficulty:** Intermediate >> Advanced  
> **Attack Chain:** SSTI (Application RCE) >> Command Injection (OS RCE)  
> **Estimated Time:** 45 – 90 minutes

---

## Overview

Welcome to **The Command Center** — a two-phase "Chained Attack" training lab
from ID-Networkers. You will escalate from an application-layer vulnerability
to full operating-system command execution.

| Phase | Vulnerability | Layer |
|-------|--------------|-------|
| **1** | Server-Side Template Injection (SSTI) | Application |
| **2** | OS Command Injection | Operating System |

---

## Objectives

### Phase 1 — Server-Side Template Injection
The application exposes a **User Profile Customizer** that lets operators
personalise their welcome greeting using Jinja2 template syntax.

**Your goal:**  
Exploit the SSTI vulnerability to **explore the server environment** and
discover the URL of a hidden *Internal Admin Debug Tool*.

### Phase 2 — OS Command Injection
The hidden debug tool is a **Network Connectivity Tester** (Ping Utility).

**Your goal:**  
Exploit the command injection vulnerability to execute arbitrary OS commands
and **retrieve the final flag** from a non-standard location on the file
system.

---

## Quick Start

### Prerequisites
- Docker & Docker Compose installed on your machine.

### Launch the Lab

```bash
cd id-networkers-combined-03
docker compose up --build
```

The application will be available at **http://localhost:8000**.

### Tear Down

```bash
docker compose down
```

---

## Project Structure

```
id-networkers-combined-03/
├── app/
│   ├── main.py              # FastAPI app (SSTI + Command Injection sinks)
│   └── templates/
│       ├── index.html        # Profile Customizer (Phase 1 attack surface)
│       └── debug.html        # Internal Debug Tool (Phase 2 attack surface)
├── secret/
│   └── flag.txt              # The final target
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── README.md                 # <-- You are here
└── SOLUTION.md               # Full walkthrough (spoilers!)
```

---

## Rules of Engagement

1. **Stay in scope** — only attack the lab container on `localhost:8000`.
2. Start with the **Profile Greeting** feature on the home page.
3. Work through Phase 1 *before* moving to Phase 2; the phases are chained.
4. The flag follows the format `IDN{...}`.
5. Consult `SOLUTION.md` only if you are stuck.

---

## Hints (expand when stuck)

<details>
<summary><b>Phase 1 — Hint 1</b></summary>
Try entering <code>{{ 7*7 }}</code> as your greeting. What do you see?
</details>

<details>
<summary><b>Phase 1 — Hint 2</b></summary>
Jinja2 templates expose some built-in globals like <code>lipsum</code>,
<code>cycler</code>, and <code>range</code>. These are Python objects — what
can you discover through their attributes?
</details>

<details>
<summary><b>Phase 1 — Hint 3</b></summary>
Environment variables often contain secrets. Can you reach
<code>os.environ</code> through the template engine?
</details>

<details>
<summary><b>Phase 2 — Hint 1</b></summary>
The ping command is constructed as <code>ping -c 4 &lt;your input&gt;</code>.
What shell characters let you chain a second command?
</details>

<details>
<summary><b>Phase 2 — Hint 2</b></summary>
The flag is <em>not</em> in a standard directory. Use <code>find</code> or
<code>ls</code> to locate it.
</details>

---

## Learning Resources

- [OWASP — Server-Side Template Injection](https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/07-Input_Validation_Testing/18-Testing_for_Server-side_Template_Injection)
- [HackTricks — SSTI (Jinja2)](https://book.hacktricks.xyz/pentesting-web/ssti-server-side-template-injection/jinja2-ssti)
- [OWASP — OS Command Injection](https://owasp.org/www-community/attacks/Command_Injection)

---

<p align="center">
  <b>© 2026 ID-Networkers Training Labs</b><br>
  <i>Combined Lab 3 — The Command Center</i>
</p>
