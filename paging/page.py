"""Keyset pagination over an ordered list of records."""

from dataclasses import dataclass
from typing import Any, Callable

from .cursor import CursorCodec


@dataclass
class Page:
    items: list[Any]
    next_cursor: str | None


def paginate(
    records: list[Any],
    codec: CursorCodec,
    sort_key: Callable[[Any], Any],
    row_id: Callable[[Any], str],
    cursor: str | None = None,
    page_size: int = 50,
) -> Page:
    ordered = sorted(records, key=lambda r: (sort_key(r), row_id(r)))
    start = 0
    if cursor:
        after_sort, after_id = codec.decode(cursor)
        for i, record in enumerate(ordered):
            if (sort_key(record), row_id(record)) > (after_sort, after_id):
                start = i
                break
        else:
            return Page(items=[], next_cursor=None)
    window = ordered[start:start + page_size]
    next_cursor = None
    if start + page_size < len(ordered) and window:
        last = window[-1]
        next_cursor = codec.encode(sort_key(last), row_id(last))
    return Page(items=window, next_cursor=next_cursor)
