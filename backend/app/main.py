from fastapi import FastAPI

app = FastAPI(title="MisoMojo API")

@app.get("/")
def root():
    return {"message": "Welcome to MisoMojo API"}