from fastapi import APIRouter

router = APIRouter()


@router.get("/home")
async def home():
    return("Welcome")


@router.get("/health")
async def health_check():
    return {"status": "Healthy",
    "service": "Data Extraction API",
    "version":"1.0.0"
    }