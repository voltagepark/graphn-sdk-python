from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AutoPayEnableRequest")


@_attrs_define
class AutoPayEnableRequest:
    """
    Attributes:
        terms_version (str):
        payment_method_id (str):
    """

    terms_version: str
    payment_method_id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        terms_version = self.terms_version

        payment_method_id = self.payment_method_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "termsVersion": terms_version,
                "paymentMethodId": payment_method_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        terms_version = d.pop("termsVersion")

        payment_method_id = d.pop("paymentMethodId")

        auto_pay_enable_request = cls(
            terms_version=terms_version,
            payment_method_id=payment_method_id,
        )

        auto_pay_enable_request.additional_properties = d
        return auto_pay_enable_request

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
