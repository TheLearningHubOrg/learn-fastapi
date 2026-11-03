"""In-memory item store with an async API, so a database can replace it later."""

import asyncio
import itertools
from dataclasses import dataclass, field
from datetime import UTC, datetime
from decimal import Decimal

from app.errors import DuplicateTitleError, ItemNotFoundError
from app.schemas import ItemCreate, ItemUpdate


def _now() -> datetime:
    return datetime.now(UTC)


@dataclass(slots=True)
class Item:
    """Domain record. Not a Pydantic model: the storage layer owns this shape."""

    id: int
    title: str
    price: Decimal
    description: str | None = None
    tags: list[str] = field(default_factory=list)
    discount_percent: int = 0
    created_at: datetime = field(default_factory=_now)
    updated_at: datetime = field(default_factory=_now)


class ItemRepository:
    def __init__(self) -> None:
        self._items: dict[int, Item] = {}
        self._ids = itertools.count(1)
        # One lock guards the check-then-write in create/update. Without it two
        # concurrent requests could both pass the duplicate-title check.
        self._lock = asyncio.Lock()

    async def list(
        self, *, offset: int, limit: int, tag: str | None = None, q: str | None = None
    ) -> tuple[list[Item], int]:
        rows = list(self._items.values())
        if tag is not None:
            rows = [row for row in rows if tag in row.tags]
        if q is not None:
            needle = q.casefold()
            rows = [row for row in rows if needle in row.title.casefold()]
        return rows[offset : offset + limit], len(rows)

    async def get(self, item_id: int) -> Item:
        try:
            return self._items[item_id]
        except KeyError:
            raise ItemNotFoundError(f"item {item_id} does not exist") from None

    async def create(self, data: ItemCreate) -> Item:
        async with self._lock:
            self._ensure_unique_title(data.title)
            item = Item(id=next(self._ids), **data.model_dump())
            self._items[item.id] = item
            return item

    async def update(self, item_id: int, patch: ItemUpdate) -> Item:
        async with self._lock:
            item = await self.get(item_id)
            # exclude_unset: only fields the client actually sent are applied.
            changes = patch.model_dump(exclude_unset=True)
            if "title" in changes and changes["title"] != item.title:
                self._ensure_unique_title(changes["title"])
            for name, value in changes.items():
                setattr(item, name, value)
            item.updated_at = _now()
            return item

    async def delete(self, item_id: int) -> None:
        async with self._lock:
            await self.get(item_id)
            del self._items[item_id]

    async def seed_demo(self) -> None:
        await self.create(ItemCreate(title="FastAPI Field Guide", price=Decimal("49.99"), tags=["book"]))
        await self.create(
            ItemCreate(title="Pydantic Pocket Reference", price=Decimal("19.50"), tags=["book", "pydantic"])
        )

    def _ensure_unique_title(self, title: str) -> None:
        wanted = title.casefold()
        if any(row.title.casefold() == wanted for row in self._items.values()):
            raise DuplicateTitleError(f"an item titled {title!r} already exists")
