"""Zambo tools for smolagents.

Every tool call runs on the Zambo execution layer and comes back with a
verifiable receipt, so the work an agent does can be checked by anyone.
"""

from .client import CLAIM_URL, ZAMBO_MCP_URL, ZamboClient
from .tools import get_zambo_tools

__version__ = "0.1.0"

__all__ = [
    "CLAIM_URL",
    "ZAMBO_MCP_URL",
    "ZamboClient",
    "get_zambo_tools",
]
