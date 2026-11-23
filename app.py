import uvicorn
from fastapi import FastAPI

from routes.admin import router as admin_router
from routes.search import router as search_router
from routes.users import router as users_router
from routes.vets import router as vets_router


app = FastAPI()

app.include_router(users_router)
app.include_router(search_router)
app.include_router(vets_router)
app.include_router(admin_router)


if __name__ == "__main__":
    uvicorn.run("app:app", reload=True)