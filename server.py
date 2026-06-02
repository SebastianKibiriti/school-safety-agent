import os
import asyncio
from mcp.server.fastmcp import FastMCP
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize FastMCP server
mcp = FastMCP("SchoolSafetyAgent")

@mcp.tool()
async def check_incident_report(location: str) -> str:
    """Check for recent safety incidents in a specific school location."""
    # Placeholder for actual logic
    return f"Scanning incident reports for {location}... No immediate threats detected."

@mcp.tool()
async def alert_security(message: str, level: str = "medium") -> str:
    """Send an alert to the school security team."""
    # Placeholder for actual logic (e.g., via Slack or Twilio)
    return f"ALERT [{level.upper()}]: {message} - Security team notified."

if __name__ == "__main__":
    mcp.run()
