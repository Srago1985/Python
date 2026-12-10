from fastapi import FastAPI
from FastAPI.ToDo import Task, TaskCreate
app = FastAPI()
tasks = []

@app.get("/health")
async def health_check():
    return {"status": "ok"}
@app.post("/tasks")
async def create_task(task: TaskCreate):
    task_id = len(tasks) + 1
    task_data = Task(id=task_id, title=task.title, description=task.description, completed=False)
    tasks.append(task_data)
    return {"task": task_data}

