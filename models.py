from sqlalchemy import create_engine, Column, String, Integer, Boolean, ForeignKey, DateTime, event
from sqlalchemy.orm import declarative_base, sessionmaker

db = create_engine("sqlite:///tasks.db")
Base = declarative_base() # Diz a classe que ela vai ser uma tabela ser uma tabela de base dados

Session = sessionmaker(bind=db, autocommit=False)
session = Session() 

@event.listens_for(db, "connect")
def eneble_foreign(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()


class User(Base):
    __tablename__ = "users"
    id = Column("id", Integer, primary_key=True, autoincrement=True)
    username = Column("userName", String, nullable=False) # Preecher obrigatorio 
    position = Column("position", String, default="Technical Workes")
    active = Column("active", Boolean, nullable=False)
    admin = Column("admin", Boolean, default=False)

    def __init__(self, username,position,active=True,admin=False):
        self.username = username
        self.position = position
        self.active = active
        self.admin = admin

class Task(Base):
    __tablename__ = "tasks"
    id = Column("id", Integer, primary_key=True, autoincrement=True)
    task = Column("task", String(75), nullable=False) # Preecher obrigatorio 
    duration = Column("duration",Integer)
    start_date = Column("expiration_date",DateTime)
    user = Column("user",ForeignKey("users.id"))
    state = Column("state", String, default="pending")

    def __init__(self,task,duration,start_date,user,state="pending"):
        self.task = task
        self.duration = duration
        self.start_date = start_date
        self.user = user
        self.state = state

    def save_task(self):
        session.add(self)
        session.commit()

    def delete_task(self):
        session.delete(self)
        session.commit()

    def update_task(self,task_up,duration_up,start_date_up,user_up,state_up):
        self.task = task_up
        self.duration = duration_up
        self.start_date = start_date_up
        self.user = user_up
        self.state = state_up
        session.commit()
