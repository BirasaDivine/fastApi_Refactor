from fastapi import APIRouter, HTTPException, BackgroundTasks
from schemas.task import TaskCreate, TaskUpdate, TaskResponse
from services import task_service
from typing import List

router = APIRouter(prefix="/tasks", tags=["Tasks"])



@router.get("/", response_model=List[TaskResponse])
async def get_tasks():
    return task_service.get_all_tasks()


@router.get("/{task_id}", response_model=TaskResponse)
async def get_task(task_id: int):
    task = task_service.get_task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.post("/", response_model=TaskResponse, status_code=201)
async def create_task(data: TaskCreate, background_tasks: BackgroundTasks):
    task = task_service.create_task(data)
    background_tasks.add_task(task_service.log_task_creation, task.id, task.title)
    return task


@router.patch("/{task_id}", response_model=TaskResponse)
async def update_task(task_id: int, data: TaskUpdate):
    task = task_service.update_task(task_id, data)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.delete("/{task_id}", status_code=204)
async def delete_task(task_id: int):
    deleted = task_service.delete_task(task_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Task not found")