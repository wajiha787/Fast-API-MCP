"""
FastAPI Task Manager Application
Save this as: app.py
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

app = FastAPI(title="Task Manager API", version="1.0.0")

# In-memory database
tasks_db = {}
task_counter = 0

class Task(BaseModel):
    title: str
    description: Optional[str] = None
    completed: bool = False

class TaskResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    completed: bool
    created_at: str

@app.get("/")
def root():
    """Root endpoint - API health check"""
    return {
        "message": "Task Manager API is running!",
        "version": "1.0.0",
        "endpoints": {
            "docs": "/docs",
            "tasks": "/tasks"
        }
    }

@app.post("/tasks", response_model=TaskResponse)
def create_task(task: Task):
    """Create a new task"""
    global task_counter
    task_counter += 1
    task_data = {
        "id": task_counter,
        "title": task.title,
        "description": task.description,
        "completed": task.completed,
        "created_at": datetime.now().isoformat()
    }
    tasks_db[task_counter] = task_data
    return task_data

@app.get("/tasks", response_model=List[TaskResponse])
def get_tasks():
    """Get all tasks"""
    return list(tasks_db.values())

@app.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task(task_id: int):
    """Get a specific task by ID"""
    if task_id not in tasks_db:
        raise HTTPException(status_code=404, detail="Task not found")
    return tasks_db[task_id]

@app.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, task: Task):
    """Update an existing task"""
    if task_id not in tasks_db:
        raise HTTPException(status_code=404, detail="Task not found")
    
    tasks_db[task_id].update({
        "title": task.title,
        "description": task.description,
        "completed": task.completed
    })
    return tasks_db[task_id]

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    """Delete a task"""
    if task_id not in tasks_db:
        raise HTTPException(status_code=404, detail="Task not found")
    
    deleted_task = tasks_db.pop(task_id)
    return {"message": "Task deleted successfully", "task": deleted_task}

if __name__ == "__main__":
    import uvicorn
    print("Starting Task Manager API...")
    print("API Docs available at: http://localhost:8000/docs")
    print("Interactive API at: http://localhost:8000/redoc")
    uvicorn.run(app, host="0.0.0.0", port=8000)