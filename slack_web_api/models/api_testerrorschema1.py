from __future__ import annotations

from typing import Any, Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkTypedExtrasModel


class ApiTesterrorschema1(SdkTypedExtrasModel):
    """Schema for error response api.test method"""

    error: str
    ok: Literal["False"] = "False"
    __pydantic_extra__: dict[str, dict[str, Any]] = Field(init=False)


class ApiTesterrorschema1Dict(TypedDict, extra_items=dict[str, Any]):  # type: ignore[call-arg, unused-ignore]
    error: str
    ok: Literal["False"]
