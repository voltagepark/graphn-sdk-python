from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.auto_pay_terms_mismatch_code import AutoPayTermsMismatchCode
from ..types import UNSET, Unset

T = TypeVar("T", bound="AutoPayTermsMismatch")


@_attrs_define
class AutoPayTermsMismatch:
    """
    Attributes:
        enabled (bool):
        current_terms_version (str): Terms version configured on graphn-cp for auto-pay consent.
        needs_reauthorization (bool): True when enabled and the accepted terms differ from currentTermsVersion.
        code (AutoPayTermsMismatchCode):
        terms_version (None | str | Unset):
        authorized_at (datetime.datetime | None | Unset):
        authorized_by_email (None | str | Unset):
        payment_method_id (None | str | Unset):
    """

    enabled: bool
    current_terms_version: str
    needs_reauthorization: bool
    code: AutoPayTermsMismatchCode
    terms_version: None | str | Unset = UNSET
    authorized_at: datetime.datetime | None | Unset = UNSET
    authorized_by_email: None | str | Unset = UNSET
    payment_method_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        current_terms_version = self.current_terms_version

        needs_reauthorization = self.needs_reauthorization

        code = self.code.value

        terms_version: None | str | Unset
        if isinstance(self.terms_version, Unset):
            terms_version = UNSET
        else:
            terms_version = self.terms_version

        authorized_at: None | str | Unset
        if isinstance(self.authorized_at, Unset):
            authorized_at = UNSET
        elif isinstance(self.authorized_at, datetime.datetime):
            authorized_at = self.authorized_at.isoformat()
        else:
            authorized_at = self.authorized_at

        authorized_by_email: None | str | Unset
        if isinstance(self.authorized_by_email, Unset):
            authorized_by_email = UNSET
        else:
            authorized_by_email = self.authorized_by_email

        payment_method_id: None | str | Unset
        if isinstance(self.payment_method_id, Unset):
            payment_method_id = UNSET
        else:
            payment_method_id = self.payment_method_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "enabled": enabled,
                "currentTermsVersion": current_terms_version,
                "needsReauthorization": needs_reauthorization,
                "code": code,
            }
        )
        if terms_version is not UNSET:
            field_dict["termsVersion"] = terms_version
        if authorized_at is not UNSET:
            field_dict["authorizedAt"] = authorized_at
        if authorized_by_email is not UNSET:
            field_dict["authorizedByEmail"] = authorized_by_email
        if payment_method_id is not UNSET:
            field_dict["paymentMethodId"] = payment_method_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        enabled = d.pop("enabled")

        current_terms_version = d.pop("currentTermsVersion")

        needs_reauthorization = d.pop("needsReauthorization")

        code = AutoPayTermsMismatchCode(d.pop("code"))

        def _parse_terms_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        terms_version = _parse_terms_version(d.pop("termsVersion", UNSET))

        def _parse_authorized_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                authorized_at_type_0 = datetime.datetime.fromisoformat(data)

                return authorized_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        authorized_at = _parse_authorized_at(d.pop("authorizedAt", UNSET))

        def _parse_authorized_by_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        authorized_by_email = _parse_authorized_by_email(
            d.pop("authorizedByEmail", UNSET)
        )

        def _parse_payment_method_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_method_id = _parse_payment_method_id(d.pop("paymentMethodId", UNSET))

        auto_pay_terms_mismatch = cls(
            enabled=enabled,
            current_terms_version=current_terms_version,
            needs_reauthorization=needs_reauthorization,
            code=code,
            terms_version=terms_version,
            authorized_at=authorized_at,
            authorized_by_email=authorized_by_email,
            payment_method_id=payment_method_id,
        )

        auto_pay_terms_mismatch.additional_properties = d
        return auto_pay_terms_mismatch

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
