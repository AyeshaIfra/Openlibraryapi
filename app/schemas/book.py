import re

from pydantic import (
    BaseModel,
    field_validator
)


class CreateBookRequest(
    BaseModel
):

    isbn: str


    @field_validator(
        "isbn"
    )
    @classmethod
    def validate_isbn(
        cls,
        value
    ):

        clean = value.replace(
            "-",
            ""
        )

        if not re.fullmatch(
            r"\d{10}|\d{13}",
            clean
        ):

            raise ValueError(
                "ISBN must contain 10 or 13 digits"
            )

        return clean


class BookResponse(
    BaseModel
):

    id: int

    isbn: str

    title: str