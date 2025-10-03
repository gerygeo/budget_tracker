from fastapi import FastApi, APIRouter


router = APIRouter(
    prefix="/items",
    tags=["Items"]
)