from typing import Literal

FrameTimeSource = Literal["chirpstack", "gps", "network"]

FRAME_TIME_SOURCE_VALUES: set[FrameTimeSource] = {
    "chirpstack",
    "gps",
    "network",
}


def check_frame_time_source(value: str) -> FrameTimeSource:
    if value in FRAME_TIME_SOURCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {FRAME_TIME_SOURCE_VALUES!r}"
    )
