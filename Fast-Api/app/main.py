from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return{"msg":"My First Fast Api"}

@app.get("/users")
def get_users():
    return{"users": ["zain", "jan" "badeen"]}

@app.post("/create")
def create_user():
    return{"msg":"User created"}

