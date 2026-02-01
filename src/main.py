from fastapi import FastAPI

from src.api import router
from src.config import settings
from src.metadata import DESCRIPTION, TAG_METADATA, TITLE, VERSION


def create_fast_api_app() -> FastAPI:
    if settings.MODE != "PROD":
        fastapi_app = FastAPI(
            title=TITLE,
            description=DESCRIPTION,
            version=VERSION,
            openapi_tags=TAG_METADATA,
        )
    else:
        fastapi_app = FastAPI(
            title=TITLE,
            description=DESCRIPTION,
            version=VERSION,
            openapi_tags=TAG_METADATA,
            docs_url=None,
            redoc_url=None,
        )

    fastapi_app.include_router(router, prefix="/api")
    return fastapi_app


app = create_fast_api_app()
