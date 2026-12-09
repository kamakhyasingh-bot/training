from fastapi import FastAPI
app = FastAPI(title="DAY 2  git practice")

@app.get("/")
def home():
    return{"message":" fastapi running"}