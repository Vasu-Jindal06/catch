from fastapi import FastAPI
from app.api.v1 import routes
from app.core.logging_config import setup_logging


def create_app():
    setup_logging()
    app = FastAPI(title="SentinelAI Backend")
    app.include_router(routes.router, prefix="/api/v1")
    return app


app = create_app()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
