from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import JSONResponse

load_dotenv()

from app.routes.task_routes import router as task_router  # noqa: E402

app = FastAPI(
    docs_url="/docs",
    redoc_url=None,
)


@app.get("/health")
def health() -> JSONResponse:
    return JSONResponse(status_code=200, content={"status": "ok"})


app.include_router(task_router)