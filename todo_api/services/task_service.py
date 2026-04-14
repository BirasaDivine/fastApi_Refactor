import models
from schemas.task import TaskCreate , TaskResponse , TaskUpdate
from typing import Optional, List
import logging

logger=logging.getLogger(__name__)

def create_task(data:TaskCreate ) -> TaskResponse:
    models.task_counter +=1
    task_id=models.task_counter
    task={
        "id" : task_id,
        "title" : data.title ,
        "description" : data.description ,
        "completed" : False
    }

    models.task_db[task_id]=task
    return TaskResponse(**task)

def get_all_tasks()->List[TaskResponse]:
    return [TaskResponse(**t) for t in models.task_db.values()]


def get_task(task_id:int) ->Optional[TaskResponse]:
  task=models.task_db.get(task_id)
  if task:
    return TaskResponse(**task)
  return None

def update_task(task_id : int , data: TaskUpdate)->Optional[TaskResponse]:
   task=models.task_db.get(task_id)
   if not task:
      return None
   if data.title is not None:
      task["title"] =data.title
   if data.description is not None :
      task["description"] = data.description
   if data.completed is not None:
      task["completed"]= data.completed
   models.task_db[task_id] = task
   return TaskResponse(**task)

def delete_task(task_id : int) -> bool:
   if task_id in models.task_db:
      del models.task_db[task_id]
      return True
   return False

def log_task_creation(task_id : int , title:str):
   logger.info(f"Task #{task_id} '{title} was created.")
   print(f"Task #{task_id} '{title}' was created")
