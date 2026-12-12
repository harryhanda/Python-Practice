from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Todo(BaseModel):
    id : int
    name : str
    task : str

todo_list = []
#Get API
@app.get("/Todo")
def get_todos():
    return todo_list

#post API
@app.post("/Todo")
def todos( td : Todo):
    todo_list.append(td)
    return td

#Get API with 
@app.get("/Todo/{id}")
def get_todo(id : int):
    for todo in todo_list:
        if todo.id == id:
            return todo
    return {"message" : "Todo not found"}

#Update API (PUT)
@app.put("/Todo/{id}")
def update_todo(id : int, updated_todo : Todo):
    for ind, todo in enumerate(todo_list):
        if todo.id == id:
            todo_list[ind] = updated_todo
            return updated_todo
    return {"message": "Todo not found"}

#delete API
@app.delete("/Todo/{id}")
def delete_todo(id :int):
    for ind, todo in enumerate(todo_list):
        if todo.id == id:
            todo_list.pop(ind)
            return {"message" : "Todo deleted successfully"}