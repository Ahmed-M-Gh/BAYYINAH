from fastapi import APIRouter, status, Depends
from src.config import get_settings, Settings


base_route = APIRouter(
    prefix="/api/v0.1.0",
    tags=["Base"]
)

@base_route.get("/health")
def health_check(app_info:Settings = Depends(get_settings)):
    return {
        "status": status.HTTP_200_OK,
        "app_name": app_info.APP_NAME,
        "app_version": app_info.APP_VERSION
    }