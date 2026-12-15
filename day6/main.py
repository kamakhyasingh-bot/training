# from fastapi import FastAPI
# from fastapi.responses import JSONResponse
# from routes.route import router

# app = FastAPI()
# app.include_router(router)


# from fastapi import FastAPI, APIRouter
# from fastapi.responses import JSONResponse
from controllers.controller import name
# router = APIRouter()


# @router.get("/health")
# def health() -> JSONResponse:
#     return JSONResponse(status_code=200, content={"status": "ok"})

print(name)