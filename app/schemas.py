"""Pydantic v2 models: the request and response contracts of the API."""

import re
from datetime import datetime
from decimal import ROUND_HALF_UP, Decimal
from typing import Annotated, Literal, Self

from pydantic import (
    AfterValidator,
    BaseModel,
    ConfigDict,
    Field,
    StringConstraints,
    computed_field,
    field_validator,
    model_validator,
)

# Reusable constrained types. Annotated keeps the base type (str, Decimal)
# visible to type checkers while Pydantic reads the metadata.
Title = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=100)]
_TAG = re.compile(r"[a-z0-9-]{1,20}")


def _check_tag(value: str) -> str:
    if not _TAG.fullmatch(value):
        raise ValueError("tags use lowercase letters, digits and '-', max 20 characters")
    return value


# StringConstraints checks `pattern` before it applies `to_lower`, so "Async"
# would fail a lowercase pattern. Normalise first, then validate afterwards.
Tag = Annotated[
    str,
    StringConstraints(strip_whitespace=True, to_lower=True),
    AfterValidator(_check_tag),
]
Price = Annotated[Decimal, Field(gt=0, max_digits=8, decimal_places=2)]
Discount = Annotated[int, Field(ge=0, le=90)]


class ItemCreate(BaseModel):
    """Body of POST /items. Unknown fields are rejected, not silently dropped."""

    model_config = ConfigDict(extra="forbid")

    title: Title
    description: str | None = Field(default=None, max_length=500)
    price: Price
    tags: list[Tag] = Field(default_factory=list, max_length=5)
    discount_percent: Discount = 0

    @field_validator("tags")
    @classmethod
    def dedupe_tags(cls, tags: list[str]) -> list[str]:
        # dict.fromkeys keeps the first occurrence and the original order.
        return list(dict.fromkeys(tags))


class ItemUpdate(BaseModel):
    """Body of PATCH /items/{id}. Every field is optional; at least one is required."""

    model_config = ConfigDict(extra="forbid")

    title: Title | None = None
    description: str | None = Field(default=None, max_length=500)
    price: Price | None = None
    tags: list[Tag] | None = Field(default=None, max_length=5)
    discount_percent: Discount | None = None

    @model_validator(mode="after")
    def require_one_field(self) -> Self:
        if not self.model_fields_set:
            raise ValueError("send at least one field to update")
        return self


class ItemRead(BaseModel):
    """Response shape. from_attributes lets it read the domain dataclass directly."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str | None
    price: Decimal
    tags: list[str]
    discount_percent: int
    created_at: datetime
    updated_at: datetime

    @computed_field  # type: ignore[prop-decorator]
    @property
    def final_price(self) -> Decimal:
        factor = Decimal(100 - self.discount_percent) / Decimal(100)
        return (self.price * factor).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


class Page[T](BaseModel):
    """Generic pagination envelope: Page[ItemRead] becomes its own OpenAPI schema."""

    items: list[T]
    total: int
    limit: int
    offset: int


class HealthResponse(BaseModel):
    status: Literal["ok"] = "ok"
    version: str
    environment: str
    uptime_seconds: float


class RuntimeInfo(BaseModel):
    python: str
    handler_thread: str


class ErrorResponse(BaseModel):
    detail: str
    code: str
