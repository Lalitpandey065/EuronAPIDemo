from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

user_db = {
    1: {"name": "Alice", "age": 30},
    2: {"name": "Bob", "age": 25}, 
    3: {"name": "Charlie", "age": 35}
}

class User(BaseModel):
    name: str
    age: int

@app.put("/user_db/data/v1/update/{user_id}")
def user_update(user_id: int, user_data: User):
    if user_id in user_db:
        user_db[user_id].update(user_data)
        return {"message": "User Updated Successfully", "user": user_db[user_id]}
    else:     
        return {"error": "User Not Found"}
    
# create a user delete api
@app.delete("/user_db/data/v1/delete/{user_id}")
def user_delete(user_id: int):      
    if user_id in user_db:
        deleted_user = user_db.pop(user_id)
        return {"message": "User Deleted Successfully", "user": deleted_user}
    else:
        return {"error": "User Not Found"}