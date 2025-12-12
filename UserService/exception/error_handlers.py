from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError
from fastapi import Request
from sqlalchemy.exc import DBAPIError

def init_error_handlers(app: FastAPI):
    
    @app.exception_handler(IntegrityError)
    async def integrity_error_handler(request, exc: IntegrityError):
        return JSONResponse(
            status_code=400,
            content={"detail": "Duplicate key: email already exists"},
        )
    
    @app.exception_handler(DBAPIError)
    async def sqlalchemy_error_handler(request: Request, exc: DBAPIError):
        return JSONResponse(
            status_code=400,
            content={
                "error": "Database error",
                "detail": str(exc.orig) if hasattr(exc, "orig") else str(exc)
            },
        )