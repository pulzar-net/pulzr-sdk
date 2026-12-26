from typing import Literal

CoverageAtGradeType0 = Literal["fair", "good", "weak"]

COVERAGE_AT_GRADE_TYPE_0_VALUES: set[CoverageAtGradeType0] = {
    "fair",
    "good",
    "weak",
}


def check_coverage_at_grade_type_0(value: str) -> CoverageAtGradeType0:
    if value in COVERAGE_AT_GRADE_TYPE_0_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {COVERAGE_AT_GRADE_TYPE_0_VALUES!r}"
    )
