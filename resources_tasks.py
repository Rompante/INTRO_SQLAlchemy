from models import Task,db
from sqlalchemy.orm import sessionmaker
from datetime import datetime
from functools import wraps

Session = sessionmaker(bind=db, autocommint=False)

#Decorador
def manage_session(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        with Session() as sessiom:
            try:
                result = func(sessiom,*args,**kwargs)
                return result
            except Exception as e:
                sessiom.rollback()
                print(f"Error: {e}")
                return None
    return wrapper

@manage_session
def registar_tarefa(session,tsk: Task):
    tsk.save_task()
    print("Task created with success")

@manage_session
def edit_task(session,id_tsk: int,udt: Task):
    task_found = Task = session.get(Task,id)
    if not task_found:
        raise ValueError("Task not found")
    task_found.update_task(udt.task,udt.duration,udt.start_date,udt.user,udt.state)
    print("Task updated with success")
    task_found.save_task()

@manage_session
def delete_task (session,id_tsk: int):
    tsk = session.get(Task,id_tsk)
    if not tsk:
        raise ValueError("Task not found")
    tsk.delete_task()
    print("Task deleted with success")

t = Task("Reunir com o Chefe", 45, datetime(2026,12,10,10,0,0), 1)
registar_tarefa(t)