from typing import Literal

CoverageCollectionFeaturePropertiesGrade = Literal["fair", "good", "weak"]

COVERAGE_COLLECTION_FEATURE_PROPERTIES_GRADE_VALUES: set[
    CoverageCollectionFeaturePropertiesGrade
] = {
    "fair",
    "good",
    "weak",
}


def check_coverage_collection_feature_properties_grade(
    value: str,
) -> CoverageCollectionFeaturePropertiesGrade:
    if value in COVERAGE_COLLECTION_FEATURE_PROPERTIES_GRADE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {COVERAGE_COLLECTION_FEATURE_PROPERTIES_GRADE_VALUES!r}"
    )
