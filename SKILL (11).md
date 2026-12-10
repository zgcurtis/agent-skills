---
name: sandbox-site-preview
description: Build or edit a static web page, then serve it from an isolated E2B cloud sandbox and return a shareable preview URL for review - so agent-generated front-end code never runs on the user's machine. Use when asked to preview, demo or share a page an agent just built.
---

# Sandbox Site Preview

Agents that write front-end code need somewhere safe to run it and a link a human can click. An E2B sandbox is a short-lived, isolated microVM: the agent uploads the files, starts a server, and hands back a public URL. When the review is done, the sandbox is killed.

## When to use
- An agent has generated a landing page, prototype or report as HTML/CSS/JS and someone needs to see it.
- A partner or customer demo needs a live link without deploying anything.
- Not for production hosting. Sandboxes are temporary by design.

## Requirements
- `pip install e2b-code-interpreter`
- `E2B_API_KEY` in the environment (free tier available at e2b.dev).

## Process
1. **Build the page** into a local folder with an `index.html` at its root. Pair with `landing-page-build` for the design itself.
2. **Run the preview script:**
   ```bash
   python scripts/preview_site.py ./site --minutes 15
   ```
   It uploads the folder, starts `python3 -m http.server` on port 3000 inside the sandbox, waits until it returns HTTP 200, and prints `https://<host>`.
3. **Review loop.** Share the URL. Collect feedback, edit locally, rerun. Each run is a fresh sandbox, so there is no stale state.
4. **Clean up.** The script always calls `sbx.kill()` in a `finally` block, on timeout or Ctrl+C.

## How it works (the four SDK calls)
```python
from e2b_code_interpreter import Sandbox

sbx = Sandbox.create(timeout=960)                          # isolated microVM
sbx.files.write("/home/user/site/index.html", html)        # upload
sbx.commands.run("python3 -m http.server 3000 --directory /home/user/site",
                 background=True)                          # serve
print("https://" + sbx.get_host(3000))                     # public URL
sbx.kill()                                                 # tear down
```

## Extending it
- **Framework apps (Vite, Next):** upload the project, run `npm install` then `npm run dev -- --host 0.0.0.0 --port 3000` in the background, and give it longer to come up.
- **Screenshots for an agent's self-critique:** run headless Chromium inside the sandbox against `localhost:3000`, download the PNG with `sbx.files.read(path, format="bytes")`, and feed it back to the model.

## Quality checks
- [ ] The URL returned HTTP 200 before it was shared.
- [ ] The sandbox is killed after the session; no orphaned sandboxes.
- [ ] No secrets were uploaded with the site folder.
