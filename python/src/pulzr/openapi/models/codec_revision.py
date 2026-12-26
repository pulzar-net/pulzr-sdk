from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.test_vector import TestVector


T = TypeVar("T", bound="CodecRevision")


@_attrs_define
class CodecRevision:
    """One commit, as `git log` shows it.

    Attributes:
        oid (str): Full commit hash.
        short_oid (str):
        message (str):
        author (str): `Name <email>`.
        author_email (None | str):
        committed_at (int): Unix seconds.
        parent (None | str):
        labels (list[str]): Tags on this commit.
        source (str): decoder.js
        test_vectors (list[TestVector]):
    """

    oid: str
    short_oid: str
    message: str
    author: str
    author_email: None | str
    committed_at: int
    parent: None | str
    labels: list[str]
    source: str
    test_vectors: list[TestVector]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        oid = self.oid

        short_oid = self.short_oid

        message = self.message

        author = self.author

        author_email: None | str
        author_email = self.author_email

        committed_at = self.committed_at

        parent: None | str
        parent = self.parent

        labels = self.labels

        source = self.source

        test_vectors = []
        for test_vectors_item_data in self.test_vectors:
            test_vectors_item = test_vectors_item_data.to_dict()
            test_vectors.append(test_vectors_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "oid": oid,
                "shortOid": short_oid,
                "message": message,
                "author": author,
                "authorEmail": author_email,
                "committedAt": committed_at,
                "parent": parent,
                "labels": labels,
                "source": source,
                "testVectors": test_vectors,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.test_vector import TestVector  # noqa: PLC0415

        d = dict(src_dict)
        oid = d.pop("oid")

        short_oid = d.pop("shortOid")

        message = d.pop("message")

        author = d.pop("author")

        def _parse_author_email(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        author_email = _parse_author_email(d.pop("authorEmail"))

        committed_at = d.pop("committedAt")

        def _parse_parent(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        parent = _parse_parent(d.pop("parent"))

        labels = cast(list[str], d.pop("labels"))

        source = d.pop("source")

        test_vectors = []
        _test_vectors = d.pop("testVectors")
        for test_vectors_item_data in _test_vectors:
            test_vectors_item = TestVector.from_dict(test_vectors_item_data)

            test_vectors.append(test_vectors_item)

        codec_revision = cls(
            oid=oid,
            short_oid=short_oid,
            message=message,
            author=author,
            author_email=author_email,
            committed_at=committed_at,
            parent=parent,
            labels=labels,
            source=source,
            test_vectors=test_vectors,
        )

        codec_revision.additional_properties = d
        return codec_revision

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
