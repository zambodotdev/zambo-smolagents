# zambo-smolagents

Zambo tools for smolagents. Your agent runs a real job on the Zambo
execution layer and gets back a **verifiable receipt** for it: a public
record anyone can open and check, showing the tool that ran, its
inputs, and its saved output.

## Quickstart: a job, then its receipt

```python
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

## Keys and the free trial

Calls need a Zambo trial or pass key. Pass it in with
`get_zambo_tools(key=...)` or set `ZAMBO_KEY` in the environment. The
key rides inside each call and is never printed.

No key yet? Calls still return, with the claim path instead of a dead
error: start the **free 72-hour trial**: call request_trial inside the
MCP (https://zambo.dev/mcp) with your email, open the confirmation
link it sends you, and your 72 hours start on your first real work
call (no card).
After the trial, a Day Pass is $0.99 for 24 hours or the Zambo Pass is
$29 for 30 days. One payment, no auto-renewal.

## What Zambo is

Zambo is the verifiable work layer for AI: 154 tools (research, prices,
audits, memory, cross-AI handover, and more), a clean handover when
work moves between AIs, and a verifiable receipt for every job, built
on AER-1, the open agent execution receipt standard.

Created by Brennan Zambo. https://zambo.dev
