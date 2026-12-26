from typing import Literal

ListDeviceStreamsResponseStreamReasonType0 = Literal[
    "closed", "disconnected", "done", "other", "unsubscribed"
]

LIST_DEVICE_STREAMS_RESPONSE_STREAM_REASON_TYPE_0_VALUES: set[
    ListDeviceStreamsResponseStreamReasonType0
] = {
    "closed",
    "disconnected",
    "done",
    "other",
    "unsubscribed",
}


def check_list_device_streams_response_stream_reason_type_0(
    value: str,
) -> ListDeviceStreamsResponseStreamReasonType0:
    if value in LIST_DEVICE_STREAMS_RESPONSE_STREAM_REASON_TYPE_0_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_DEVICE_STREAMS_RESPONSE_STREAM_REASON_TYPE_0_VALUES!r}"
    )
