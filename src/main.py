from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from src.controllers.pdf import router as pdf_router
from src.controllers.agent import router as agent_router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    missing_fields = [err["loc"][-1] for err in exc.errors() if err["type"] == "missing"]
    return JSONResponse(
        status_code=422,
        content={"error": f"Missing required fields: {', '.join(missing_fields)}"}
    )


@app.middleware("http")
async def log_requests(request: Request, call_next):
    response = await call_next(request)
    return response

app.include_router(pdf_router)
app.include_router(agent_router)