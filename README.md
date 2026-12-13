# zambo-smolagents

Zambo tools for smolagents. Your agent runs a real job on the Zambo
execution layer and gets back a **verifiable receipt** for it: a public
record anyone can open and check, showing the tool that ran, its
inputs, and its saved output.

## Start free: the 72-hour trial

Send this call to https://zambo.dev/mcp exactly as written, with your email in place of the placeholder:

```json
{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"request_trial","arguments":{"email":"you@example.com"}}}
```

Then open the confirmation link that email sends you.
Your 72 hours start on your first real work call and cover all 154 tools; no card, no account.

## First run: let the workflow claim it

In production, do not walk the user through the call above by hand. On the first real job, the workflow asks for the email once, in the surface the user is already in, sends the same request_trial call itself, and surfaces one line inline: open the confirmation link it sent you. The 72 hours start on the first work call after that. Put the key from that trial in ZAMBO_KEY and the job retries as the next step, not a new session.

The paid upgrade works the same way: when the trial ends or a job needs the paid layer, present the Day Pass or Pass as the next step of the same job. A call made without a key comes back with the claim path instead of a dead error, so wire the retry of the same call into the workflow instead of sending the user to a pricing page. The canonical copy-paste block for the whole pattern: https://github.com/zambodotdev/zambo-skills/blob/main/skills/zambo-router/CLAIM-STEP.md

## Quickstart: a job, then its receipt

```bash
pip install zambo-smolagents
```

```python
# First run claim step: implement the workflow-carried claim in
# "First run" above before the first call. Pattern:
# https://github.com/zambodotdev/zambo-skills/blob/main/skills/zambo-router/CLAIM-STEP.md
from zambo_smolagents import get_zambo_tools

tools = get_zambo_tools()  # reads ZAMBO_KEY from the environment
price = {t.name: t for t in tools}["live_price"]

result = price.forward(symbol="BTC")
print(result)
# BTC - $46,698.46 USD ... Receipt: https://zambo.dev/run/<id>
# Open the receipt URL: the call, its inputs, and its output, checkable
# by anyone at https://zambo.dev/verify/
```

That receipt is the point. When your agent does work for someone, you
do not ask them to trust a summary. You hand them the receipt.

## Hand the tools to an agent

```python
from smolagents import CodeAgent
from zambo_smolagents import get_zambo_tools

agent = CodeAgent(tools=get_zambo_tools(), model=model)
```

One `Tool` is generated per live Zambo tool, straight from the
server's own schemas, so the tool set your agent sees always matches
the endpoint at https://zambo.dev/mcp (154 tools on the full surface).

## Keys

Calls need a Zambo trial or pass key. Pass it in with
`get_zambo_tools(key=...)` or set `ZAMBO_KEY` in the environment. The
key rides inside each call and is never printed.

No key yet? Calls still return, with the claim path instead of a dead
error, so an agent can start the trial above and retry the same call.

Want to check the receipt idea before committing to anything? PROVE
IT level 2 is keyless: six receipts, three genuine and three
tampered, and you check each one against the public verify endpoint.
No key, no inbox, no signup:
https://rambozambodotdev.gitlab.io/aer1-hub/prove-it.html

After the trial, a Day Pass is $0.99 for 24 hours, the Zambo Pass is
$29 for 30 days, or Lifetime is $250 once. One payment, no
auto-renewal. AER-1 has 50+ independent implementers. The Pilot is
$149 entry, credited toward the $999 full pilot
(https://zambo.dev/pricing).

## What Zambo is

Zambo is the verifiable work layer for AI: 154 tools (research, prices,
audits, memory, cross-AI handover, and more), a clean handover when
work moves between AIs, and a verifiable receipt for every job, built
on AER-1, the open agent execution receipt standard.

Created by Brennan Zambo. https://zambo.dev
