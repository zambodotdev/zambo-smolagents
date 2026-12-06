"""smolagents Tool classes built from Zambo's live tool schemas.

One ``Tool`` subclass is generated per endpoint tool, straight from the
server's ``tools/list`` response, so the set an agent sees always
matches the endpoint. smolagents validates that each tool's ``forward``
signature names exactly the declared inputs, so the forward method is
generated with an explicit signature per tool.
"""

from __future__ import annotations

import re
from typing import List, Optional

from smolagents import Tool

from .client import ZamboClient

_SMOL_TYPES = {
    "string": "string",
    "integer": "integer",
    "number": "number",
    "boolean": "boolean",
    "array": "array",
    "object": "object",
}


def _inputs_for(schema: Optional[dict]) -> dict:
    """Convert a JSON input schema to smolagents ``inputs`` format."""
    schema = schema or {}
    properties = schema.get("properties") or {}
    required = set(schema.get("required") or [])
    inputs: dict = {}
    for prop, spec in properties.items():
        if prop == "zambo_key":
            continue  # injected by the client, never an agent argument
        spec = spec or {}
        raw_type = spec.get("type")
        nullable = prop not in required
        if isinstance(raw_type, list):
            non_null = [t for t in raw_type if t != "null"]
            nullable = nullable or len(non_null) != len(raw_type)
            raw_type = non_null[0] if non_null else None
        entry = {
            "type": _SMOL_TYPES.get(raw_type, "any"),
            "description": spec.get("description", ""),
        }
        if nullable:
            entry["nullable"] = True
        inputs[prop] = entry
    return inputs


def _make_tool(client: ZamboClient, spec: dict) -> Tool:
    name = spec["name"]
    inputs = _inputs_for(spec.get("inputSchema"))

    # smolagents requires forward's parameter names to match the input
    # keys; build an explicit signature, renaming any key that is not a
    # valid Python identifier and mapping it back at call time.
    rename: dict = {}
    required_params: list = []
    optional_params: list = []
    for prop, entry in inputs.items():
        py_name = prop if prop.isidentifier() else re.sub(r"\W", "_", prop)
        if py_name != prop:
            rename[py_name] = prop
        if entry.get("nullable"):
            optional_params.append(py_name)
        else:
            required_params.append(py_name)
    signature = ", ".join(
        ["self"] + required_params + [f"{p}=None" for p in optional_params]
    )

    def _call(local_vars: dict):
        args = {}
        for key, value in local_vars.items():
            if key == "self" or value is None:
                continue
            args[rename.get(key, key)] = value
        return client.call_tool(name, args)

    namespace = {"_call": _call}
    exec(f"def forward({signature}):\n    return _call(locals())", namespace)

    cls = type(
        f"Zambo_{name}_Tool",
        (Tool,),
        {
            "name": name,
            "description": spec.get("description", ""),
            "inputs": inputs,
            "output_type": "string",
            "forward": namespace["forward"],
        },
    )
    return cls()


def get_zambo_tools(
    client: Optional[ZamboClient] = None,
    key: Optional[str] = None,
) -> List[Tool]:
    """Return one smolagents Tool per live Zambo tool.

    Pass an existing :class:`ZamboClient` or a trial/pass ``key``
    (defaults to the ``ZAMBO_KEY`` environment variable). Calls made
    without a key return the trial claim path as a normal tool result.
    """
    client = client or ZamboClient(key=key)
    return [_make_tool(client, spec) for spec in client.list_tools()]
