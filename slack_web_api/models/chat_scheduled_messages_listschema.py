from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .response_metadata import ResponseMetadata, ResponseMetadataDict
from .scheduled_message import ScheduledMessage, ScheduledMessageDict


class ChatScheduledMessagesListschema(SdkBaseModel):
    """Schema for successful response from chat.scheduledMessages.list method"""

    ok: Literal["True"] = "True"
    response_metadata: ResponseMetadata
    scheduled_messages: list[ScheduledMessage]


class ChatScheduledMessagesListschemaDict(TypedDict):
    ok: Literal["True"]
    response_metadata: ResponseMetadataDict
    scheduled_messages: list[ScheduledMessageDict]
