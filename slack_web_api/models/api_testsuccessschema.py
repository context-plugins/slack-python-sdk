from __future__ import annotations

from typing import Any, Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkTypedExtrasModel


class ApiTestsuccessschema(SdkTypedExtrasModel):
    """Schema for successful response api.test method"""

    ok: Literal["True"] = "True"
    __pydantic_extra__: dict[str, dict[str, Any]] = Field(init=False)


class ApiTestsuccessschemaDict(TypedDict, extra_items=dict[str, Any]):  # type: ignore[call-arg, unused-ignore]
    ok: Literal["True"]
