from typing import Literal

OnboardingCodecDecoder = Literal["cayenne_lpp", "javascript"]

ONBOARDING_CODEC_DECODER_VALUES: set[OnboardingCodecDecoder] = {
    "cayenne_lpp",
    "javascript",
}


def check_onboarding_codec_decoder(value: str) -> OnboardingCodecDecoder:
    if value in ONBOARDING_CODEC_DECODER_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ONBOARDING_CODEC_DECODER_VALUES!r}"
    )
