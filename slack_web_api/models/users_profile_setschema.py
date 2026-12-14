from __future__ import annotations

from typing import Literal

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .userprofileobject import Userprofileobject, UserprofileobjectDict


class UsersProfileSetschema(SdkBaseModel):
    """Schema for successful response from users.profile.set method"""

    email_pending: Optional[EmailStr] = UNSET
    ok: Literal["True"] = "True"
    profile: Userprofileobject
    username: str


class UsersProfileSetschemaDict(TypedDict):
    email_pending: NotRequired[EmailStr]
    ok: Literal["True"]
    profile: UserprofileobjectDict
    username: str
