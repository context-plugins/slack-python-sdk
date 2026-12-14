from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .fileobject import Fileobject, FileobjectDict


class FilesRevokePublicUrLschema(SdkBaseModel):
    """Schema for successful response from files.revokePublicURL method"""

    file: Fileobject
    ok: Literal["True"] = "True"


class FilesRevokePublicUrLschemaDict(TypedDict):
    file: FileobjectDict
    ok: Literal["True"]
