from sqlalchemy import create_engine, Column, String, Integer
from sqlalchemy.orm import sessionmaker, declarative_base, Session
from fastapi import FastAPI, Depends, HTTPException

app = FastAPI()

DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    DATABASE_URL,
    connect_args = {"check_same_thread":False})

Base = declarative_base()
sessionLocal = sessionmaker(bind = engine)

class Todo(Base):
    __tablename__ = "todos"
    id = Column(Integer, primary_key = True, index = True)
    title = Column(String)
    completed = Column(String)

Base.metadata.create_all(bind = engine)

def get_db():
    db = sessionLocal()
    try:
       yield db
    finally:
        db.close()

#Create API
@app.post("/todos")
def create_todos(title:str, db:Session = Depends(get_db)):
    todo = Todo(title = title, completed = "False")
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return{
        "message":"data created",
        "data": todo
    }

#Get whole data
@app.get("/todos")
def get_todos(db:Session = Depends(get_db)):
    todo = db.query(Todo).all()
    return{ "message":" data fetched",
           "data" : todo}

#Get data with specified ID
@app.get("/todos/{todos_id}")
def Get_todo(todos_id : int, db:Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todos_id).first()
    if not todo:
        raise HTTPException(status_code = 404, detail = "User not found")
    return{
         "message" : "data Fetched",
         "data" : todo
    }

#update with PUT API
@app.put("/todos/{todos_id}")
def update_user(todos_id : int,title : str, db:Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todos_id).first()
    if not todo:
        raise  HTTPException(status_code = 404, detail = "User not found")
    todo.title = title
    db.commit()
    db.refresh(todo)
    return { "message": "Data Updated",
            "data" : todo}

#delete API
@app.delete("/todos/{todos_id}")
def delete_todos(todos_id : int, db: Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todos_id).first()
    if not todo:
         raise  HTTPException(status_code = 404, detail = "User not found")
    db.delete(todo)
    db.commit()
    return{"message" : " Data deleted"}

    





