from sqlalchemy import select

from app.models.book import Book


class BookRepository:

    async def get_by_isbn(
        self,
        session,
        isbn
    ):

        query = select(
            Book
        ).where(
            Book.isbn == isbn
        )

        result = (
            await session.execute(
                query
            )
        )

        return (
            result.scalar_one_or_none()
        )

    async def create(
        self,
        session,
        book
    ):

        session.add(book)

        await session.commit()

        await session.refresh(
            book
        )

        return book


book_repo = (
    BookRepository()
)