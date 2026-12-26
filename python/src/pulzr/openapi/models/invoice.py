from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.invoice_status import InvoiceStatus, check_invoice_status
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.invoice_org import InvoiceOrg
    from ..models.invoice_period import InvoicePeriod


T = TypeVar("T", bound="Invoice")


@_attrs_define
class Invoice:
    """Pulzr's own invoice, issued when a month closes from its closed statements. Money is a decimal string. Addressed by
    `id`, which cannot be guessed.

        Attributes:
            id (UUID):
            number (str): PZR-<year>-<0001>, gapless through the year.
            org (InvoiceOrg):
            bill_to (str): The legal name it is addressed to.
            period (InvoicePeriod):
            issued_on (datetime.date):
            due_on (datetime.date):
            status (InvoiceStatus):
            total (str):
            currency (str):
            credited (str): Credit notes against it.
            balance (str): Left to pay while it is open.
            paid_at (None | str | Unset):
            voided_at (None | str | Unset):
            void_reason (None | str | Unset):
            payment_url (None | str | Unset):
            replaces (None | str | Unset): The number of the void invoice this one reissues.
    """

    id: UUID
    number: str
    org: InvoiceOrg
    bill_to: str
    period: InvoicePeriod
    issued_on: datetime.date
    due_on: datetime.date
    status: InvoiceStatus
    total: str
    currency: str
    credited: str
    balance: str
    paid_at: None | str | Unset = UNSET
    voided_at: None | str | Unset = UNSET
    void_reason: None | str | Unset = UNSET
    payment_url: None | str | Unset = UNSET
    replaces: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        number = self.number

        org = self.org.to_dict()

        bill_to = self.bill_to

        period = self.period.to_dict()

        issued_on = self.issued_on.isoformat()

        due_on = self.due_on.isoformat()

        status: str = self.status

        total = self.total

        currency = self.currency

        credited = self.credited

        balance = self.balance

        paid_at: None | str | Unset
        if isinstance(self.paid_at, Unset):
            paid_at = UNSET
        else:
            paid_at = self.paid_at

        voided_at: None | str | Unset
        if isinstance(self.voided_at, Unset):
            voided_at = UNSET
        else:
            voided_at = self.voided_at

        void_reason: None | str | Unset
        if isinstance(self.void_reason, Unset):
            void_reason = UNSET
        else:
            void_reason = self.void_reason

        payment_url: None | str | Unset
        if isinstance(self.payment_url, Unset):
            payment_url = UNSET
        else:
            payment_url = self.payment_url

        replaces: None | str | Unset
        if isinstance(self.replaces, Unset):
            replaces = UNSET
        else:
            replaces = self.replaces

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "number": number,
                "org": org,
                "billTo": bill_to,
                "period": period,
                "issuedOn": issued_on,
                "dueOn": due_on,
                "status": status,
                "total": total,
                "currency": currency,
                "credited": credited,
                "balance": balance,
            }
        )
        if paid_at is not UNSET:
            field_dict["paidAt"] = paid_at
        if voided_at is not UNSET:
            field_dict["voidedAt"] = voided_at
        if void_reason is not UNSET:
            field_dict["voidReason"] = void_reason
        if payment_url is not UNSET:
            field_dict["paymentUrl"] = payment_url
        if replaces is not UNSET:
            field_dict["replaces"] = replaces

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.invoice_org import InvoiceOrg  # noqa: PLC0415
        from ..models.invoice_period import InvoicePeriod  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        number = d.pop("number")

        org = InvoiceOrg.from_dict(d.pop("org"))

        bill_to = d.pop("billTo")

        period = InvoicePeriod.from_dict(d.pop("period"))

        issued_on = datetime.date.fromisoformat(d.pop("issuedOn"))

        due_on = datetime.date.fromisoformat(d.pop("dueOn"))

        status = check_invoice_status(d.pop("status"))

        total = d.pop("total")

        currency = d.pop("currency")

        credited = d.pop("credited")

        balance = d.pop("balance")

        def _parse_paid_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        paid_at = _parse_paid_at(d.pop("paidAt", UNSET))

        def _parse_voided_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        voided_at = _parse_voided_at(d.pop("voidedAt", UNSET))

        def _parse_void_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        void_reason = _parse_void_reason(d.pop("voidReason", UNSET))

        def _parse_payment_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_url = _parse_payment_url(d.pop("paymentUrl", UNSET))

        def _parse_replaces(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        replaces = _parse_replaces(d.pop("replaces", UNSET))

        invoice = cls(
            id=id,
            number=number,
            org=org,
            bill_to=bill_to,
            period=period,
            issued_on=issued_on,
            due_on=due_on,
            status=status,
            total=total,
            currency=currency,
            credited=credited,
            balance=balance,
            paid_at=paid_at,
            voided_at=voided_at,
            void_reason=void_reason,
            payment_url=payment_url,
            replaces=replaces,
        )

        invoice.additional_properties = d
        return invoice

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
