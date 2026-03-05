from fastapi import APIRouter, HTTPException
from app.services.document_parser import extract_text
from app.services.outline_generator import generate_outline

router = APIRouter(prefix="/generate", tags=["generate"])


@router.post("/")
async def generate_presentation(data: dict):
    path = data.get("path")
    if not path or not isinstance(path, str):
        raise HTTPException(status_code=400, detail="Missing or invalid 'path' in request body.")

    try:
        text = extract_text(path)
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except (ValueError, OSError) as e:
        raise HTTPException(status_code=422, detail=f"Could not read file: {e}")

    try:
        outline = generate_outline(text)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Outline generation failed: {e}")

    return {"outline": outline}
