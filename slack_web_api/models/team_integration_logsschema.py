from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .log import Log, LogDict
from .pagingobject import Pagingobject, PagingobjectDict


class TeamIntegrationLogsschema(SdkBaseModel):
    """Schema for successful response from team.integrationLogs method"""

    logs: list[Log]
    ok: Literal["True"] = "True"
    paging: Pagingobject


class TeamIntegrationLogsschemaDict(TypedDict):
    logs: list[LogDict]
    ok: Literal["True"]
    paging: PagingobjectDict
