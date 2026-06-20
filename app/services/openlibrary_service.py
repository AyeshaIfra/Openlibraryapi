import httpx

from app.core.config import settings


class OpenLibraryService:

    async def fetch_book(
        self,
        isbn: str
    ):

        url = (
            f"{settings.OPEN_LIBRARY_BASE_URL}"
            f"/isbn/{isbn}.json"
        )

        async with httpx.AsyncClient(
            timeout=settings.HTTP_TIMEOUT,
            follow_redirects=True
        ) as client:

            response = await client.get(
                url
            )

            if response.status_code == 404:
                return None

            response.raise_for_status()

            return response.json()


openlibrary_service = OpenLibraryService()