"""CRUD endpoints for items."""

from typing import Annotated

from fastapi import APIRouter, Depends, Path, Query, Request, Response, status

from app.dependencies import AuditDep, PaginationDep, RepositoryDep, require_api_key
from app.schemas import ErrorResponse, ItemCreate, ItemRead, ItemUpdate, Page, Tag

router = APIRouter(
    prefix="/items",
    tags=["items"],
    responses={404: {"model": ErrorResponse, "description": "Item not found"}},
)

ItemId = Annotated[int, Path(ge=1, description="Numeric item id")]
WriteGuard = [Depends(require_api_key)]


@router.get("")
async def list_items(
    repo: RepositoryDep,
    page: PaginationDep,
    tag: Annotated[Tag | None, Query()] = None,
    q: Annotated[str | None, Query(min_length=2, max_length=50)] = None,
) -> Page[ItemRead]:
    rows, total = await repo.list(offset=page.offset, limit=page.limit, tag=tag, q=q)
    return Page[ItemRead](
        items=[ItemRead.model_validate(row) for row in rows],
        total=total,
        limit=page.limit,
        offset=page.offset,
    )


@router.get("/{item_id}")
async def get_item(item_id: ItemId, repo: RepositoryDep) -> ItemRead:
    return ItemRead.model_validate(await repo.get(item_id))


@router.post(
    "",
    status_code=status.HTTP_201_CREATED,
    dependencies=WriteGuard,
    responses={409: {"model": ErrorResponse, "description": "Duplicate title"}},
)
async def create_item(
    payload: ItemCreate,
    repo: RepositoryDep,
    audit: AuditDep,
    request: Request,
    response: Response,
) -> ItemRead:
    item = await repo.create(payload)
    # url_for builds the URL from the route name, so it follows prefix changes.
    response.headers["Location"] = str(request.url_for("get_item", item_id=item.id))
    audit.append(f"created item {item.id}")
    return ItemRead.model_validate(item)


@router.patch("/{item_id}", dependencies=WriteGuard)
async def update_item(item_id: ItemId, patch: ItemUpdate, repo: RepositoryDep, audit: AuditDep) -> ItemRead:
    item = await repo.update(item_id, patch)
    audit.append(f"updated item {item.id}: {sorted(patch.model_fields_set)}")
    return ItemRead.model_validate(item)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=WriteGuard)
async def delete_item(item_id: ItemId, repo: RepositoryDep, audit: AuditDep) -> None:
    await repo.delete(item_id)
    audit.append(f"deleted item {item_id}")
