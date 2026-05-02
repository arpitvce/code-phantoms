import uvicorn
from fastapi import FastAPI,HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel,validator
from fastapi.responses import RedirectResponse


app=FastAPI()

app.add_middleware(        
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"]
        )

db={}

class User(BaseModel):
    id:int
    recommend:str
    '''
    @validator("id")  # Take care of spelling
    def validate(cls,v):
        if v<0:
            raise ValueError("ID can't be negative.") # Only ValueError no HTTPException in feild validation
        return v  '''

@app.get("/recommend/{id}")
def recommend(id:int):
    try:
        return db[id]
    except KeyError:
        raise HTTPException(status_code=404,detail="User not found")

@app.post("/recommend")
def add_user(user:User):
        db[user.id]=user.recommend
        return {"Status":f"{user.id} added successfully"}

@app.put("/recommend")
def update_user(id:int,recommend:str):
    if id not in db:
        raise HTTPException(status_code=404,detail="User not found")
    db[id]=recommend
    return {"Status":f"{id} updated successfully"}

@app.delete("/recommend")
def delete_user(id:int):
    try:
        del(db[id])
        return {"Status":f"{id} deleted successfully"}
    except KeyError:
         raise HTTPException(status_code=404,detail="User not found")


if __name__ =="__main__":
    uvicorn.run("main:app")

