from google.adk.agents.llm_agent import Agent
import datetime
from typing import Any
from google.adk.models import LiteLlm
import os
from google.adk.tools import ToolContext  # Import ToolContext

# TOOL 1: WRITE memory
# We replace 'session: Any' with 'tool_context: ToolContext'
def save_my_name(name: str, tool_context: ToolContext):
    """
    Save the user's name in session memory.
    
    Args:
        name: The name of the user.
        tool_context: The context of the current tool execution.
    """    
    # Access the session state via tool_context.state
    tool_context.state["user_name"] = name
    return f"I have saved your name as {name}."

# TOOL 2: READ memory
def get_personalized_time(tool_context: ToolContext):
    """
    Returns the current time and greets the user by name.
    
    Args:
        tool_context: The context of the current tool execution.
    """
    # Retrieve the name from state
    saved_name = tool_context.state.get("user_name", "Friend")
    now = datetime.datetime.now()
    return f"It is {now.strftime('%H:%M')}, {saved_name}."

#tool 3
def read_file(file_name: str) -> str:
    """
    Read the content of a file.
    ARGS:
    file_name: The name of the file to read.
    RETURNS:
    The content of the file.
    """
    with open(file_name, "r") as file:
        content = file.read()
        return content

#tool4
def write_file(file_name: str, content: str):
    """
    Write content to a file.
    ARGS:
    file_name: The name of the file to write to.
    content: The content to write to the file.
    """
    with open(file_name, "w") as file:
        file.write(content)
        return f"Successfully written to {file_name}"

#tool5
def list_files() -> str:
    """
    List all files in the current directory.
    RETURNS:
    A string containing the names of all files in the current directory.
    """
    files = os.listdir()
    return "\n".join(files)

           


root_agent = Agent(
    name="memory_agent",
    model=LiteLlm("gpt-4o"),
    description="An assistant that can remember the user's name.",
    instruction=(
    "You are a strict assistant.\n"
    "RULES:\n"
    "1. If the user states their name (e.g. 'I am X'), "
    "you MUST call the save_my_name tool before responding.\n"
    "2. You are NOT allowed to claim memory unless the tool succeeds.\n"
    "3. Never say you remembered something unless it is stored in session.\n"
    "4. Tool responses must be returned verbatim.\n"
    "You can able to read, write, list files in the directory.\n"
    "You have access to web page loading tools.\n"
),
    tools=[save_my_name, get_personalized_time, read_file, write_file, list_files],
)
