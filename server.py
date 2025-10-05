from fastmcp import FastMCP
import httpx
from typing import Optional

# Initialize FastMCP server
mcp = FastMCP("Task Manager MCP Server")

BASE_URL = "http://localhost:8000"

@mcp.tool()
def create_task(title: str, description: str = "", completed: bool = False) -> dict:
    """
    Create a new task in the Task Manager.
    
    Args:
        title: The title of the task
        description: Optional description of the task
        completed: Whether the task is completed (default: False)
    
    Returns:
        dict: The created task with id, title, description, completed status, and created_at timestamp
    """
    try:
        with httpx.Client() as client:
            response = client.post(
                f"{BASE_URL}/tasks",
                json={
                    "title": title,
                    "description": description,
                    "completed": completed
                }
            )
            response.raise_for_status()
            return response.json()
    except Exception as e:
        return {"error": str(e)}

@mcp.tool()
def get_all_tasks() -> dict:
    """
    Get all tasks from the Task Manager.
    
    Returns:
        dict: List of all tasks
    """
    try:
        with httpx.Client() as client:
            response = client.get(f"{BASE_URL}/tasks")
            response.raise_for_status()
            return {"tasks": response.json()}
    except Exception as e:
        return {"error": str(e)}

@mcp.tool()
def get_task(task_id: int) -> dict:
    """
    Get a specific task by its ID.
    
    Args:
        task_id: The ID of the task to retrieve
    
    Returns:
        dict: The task details
    """
    try:
        with httpx.Client() as client:
            response = client.get(f"{BASE_URL}/tasks/{task_id}")
            response.raise_for_status()
            return response.json()
    except Exception as e:
        return {"error": str(e)}

@mcp.tool()
def update_task(task_id: int, title: str, description: str = "", completed: bool = False) -> dict:
    """
    Update an existing task.
    
    Args:
        task_id: The ID of the task to update
        title: The new title of the task
        description: The new description of the task
        completed: Whether the task is completed
    
    Returns:
        dict: The updated task details
    """
    try:
        with httpx.Client() as client:
            response = client.put(
                f"{BASE_URL}/tasks/{task_id}",
                json={
                    "title": title,
                    "description": description,
                    "completed": completed
                }
            )
            response.raise_for_status()
            return response.json()
    except Exception as e:
        return {"error": str(e)}

@mcp.tool()
def delete_task(task_id: int) -> dict:
    """
    Delete a task by its ID.
    
    Args:
        task_id: The ID of the task to delete
    
    Returns:
        dict: Confirmation message
    """
    try:
        with httpx.Client() as client:
            response = client.delete(f"{BASE_URL}/tasks/{task_id}")
            response.raise_for_status()
            return response.json()
    except Exception as e:
        return {"error": str(e)}

@mcp.tool()
def get_api_status() -> dict:
    """
    Check if the Task Manager API is running.
    
    Returns:
        dict: API status information
    """
    try:
        with httpx.Client() as client:
            response = client.get(f"{BASE_URL}/")
            response.raise_for_status()
            return response.json()
    except Exception as e:
        return {"error": str(e), "status": "API is not running"}

if __name__ == "__main__":
    mcp.run()