from typing import Literal

PartnerSignInInputAlgorithmsItem = Literal["ES256", "PS256", "RS256"]

PARTNER_SIGN_IN_INPUT_ALGORITHMS_ITEM_VALUES: set[PartnerSignInInputAlgorithmsItem] = {
    "ES256",
    "PS256",
    "RS256",
}


def check_partner_sign_in_input_algorithms_item(
    value: str,
) -> PartnerSignInInputAlgorithmsItem:
    if value in PARTNER_SIGN_IN_INPUT_ALGORITHMS_ITEM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PARTNER_SIGN_IN_INPUT_ALGORITHMS_ITEM_VALUES!r}"
    )
