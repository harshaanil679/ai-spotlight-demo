from fastapi import APIRouter, HTTPException
from fastapi.responses import PlainTextResponse
from pydantic import BaseModel
from backend.app.services.items_service import get_items, create_item
from backend.app.utils.file_utils import read_storage_file

router = APIRouter()


class ItemIn(BaseModel):
    name: str
    price: float


@router.get("/items")
def list_items():
    return get_items()


@router.post("/items", status_code=201)
def add_item(item: ItemIn):
    try:
        return create_item(item.name, item.price)
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))


@router.get("/files/{path:path}", response_class=PlainTextResponse)
def get_file(path: str):
    try:
        return read_storage_file(path)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="File not found")
    except PermissionError:
        raise HTTPException(status_code=400, detail="Access denied")
