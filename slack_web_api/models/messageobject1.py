from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Messageobject1(SdkBaseModel):
    attachments: Optional[list[dict[str, Any]]] = UNSET
    blocks: Optional[dict[str, Any]] = UNSET
    text: str


class Messageobject1Dict(TypedDict):
    attachments: NotRequired[list[dict[str, Any]]]
    blocks: NotRequired[dict[str, Any]]
    text: str
