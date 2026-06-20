from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.ext.asyncio import (
    AsyncSession
)

from app.schemas.book import (
    CreateBookRequest
)

from app.db.session import (
    get_session
)

from app.services.book_service import (
    book_service
)


router = APIRouter()


@router.post(
    "/books",
    status_code=201
)
async def create_book(
    request: CreateBookRequest,
    session: AsyncSession = Depends(
        get_session
    )
):

    try:

        result = (
            await book_service.create(
                request.isbn,
                session
            )
        )

        return {
            "id": result.id,
            "isbn": result.isbn,
            "title": result.title
        }

    except Exception as e:

        if str(e) == "Duplicate":

            raise HTTPException(
                status_code=409,
                detail="ISBN already exists"
            )

        if str(e) == "Book not found":

            raise HTTPException(
                status_code=404,
                detail="Book not found"
            )

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )