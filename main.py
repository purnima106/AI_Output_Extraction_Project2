from fastapi import FastAPI
from fastapi.responses import RedirectResponse

from api.routes import router

app = FastAPI(title="Data Extraction API",
            description="AI-powered structured data extraction",
            version="1.0.0")

# @app.get("/", include_in_schema=False)
# async def root():
#     return RedirectResponse(url="/docs")

app.include_router(router)
