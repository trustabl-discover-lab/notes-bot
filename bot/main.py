"""A small notes agent (LangGraph) for the Trustabl Discover live check. Test data, never run."""
from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent


@tool
def count_notes(folder: str) -> int:
    """Count the notes in a folder."""
    return len(folder)


notes_agent = create_react_agent(
    "openai:gpt-4.1-mini",
    tools=[count_notes],
    prompt="You help people find their notes.",
)
