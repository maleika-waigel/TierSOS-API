from fastapi import FastAPI
import uvicorn

app = FastAPI()


@app.get("/")
def home():
    return {"message": "TierSOS API funktioniert!"}


if __name__ == "__main__":
    uvicorn.run("app:app", reload=True)