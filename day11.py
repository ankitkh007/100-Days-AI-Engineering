from datetime import date
from typing import Literal

from pydantic import BaseModel, Field


class Receipt(BaseModel):

    name: str = Field(
        description="Name of the merchant",
        min_length=1
    )

    date: date = Field(
        description="Transaction date"
    )

    amount: float = Field(
        gt=0,
        description="Final amount paid in INR"
    )

    category: Literal[
        "food",
        "travel",
        "shopping",
        "bills",
        "other"
    ]