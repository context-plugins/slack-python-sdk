from __future__ import annotations

from typing import Any, Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkTypedExtrasModel


class UsersCountserrorschema1Error(SdkTypedExtrasModel):
    """Schema for error response users.getPresence method"""

    error: str
    ok: Literal["False"] = "False"
    __pydantic_extra__: dict[str, dict[str, Any]] = Field(init=False)


class UsersCountserrorschema1ErrorDict(TypedDict, extra_items=dict[str, Any]):  # type: ignore[call-arg, unused-ignore]
    error: str
    ok: Literal["False"]
