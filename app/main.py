from fastapi import FastAPI
from scalar_fastapi import get_scalar_api_reference
from app.routes.note import note_router

app = FastAPI()

app.include_router(note_router)


@app.get("/scalar", include_in_schema=False)
async def scalar_html():
    if app.openapi_url is None:
        return {"message": "openapi_url is None"}
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title=app.title,
    )
