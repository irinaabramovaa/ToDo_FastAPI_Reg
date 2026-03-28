from pathlib import Path
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from app.routers import auth, tasks

BASE_DIR = Path(__file__).parent.parent
app = FastAPI(title="FastAPI Pro")

app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

# ✅ ТОЛЬКО directory!
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(tasks.router, prefix="/tasks", tags=["tasks"])

@app.get("/")
async def root(request: Request):
    return templates.TemplateResponse(
        request=request,           # Первый: Request
        name="login.html",         # Второй: имя шаблона
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)