from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.inference_router_revision_status import InferenceRouterRevisionStatus

if TYPE_CHECKING:
    from ..models.inference_router_routing import InferenceRouterRouting


T = TypeVar("T", bound="InferenceRouterRevision")


@_attrs_define
class InferenceRouterRevision:
    """
    Attributes:
        number (int):
        status (InferenceRouterRevisionStatus):
        routing (InferenceRouterRouting): The configuration model-gateway executes. The request-type table picks among
            models for the mode; the first route whose phrases match narrows the pool first.
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
    """

    number: int
    status: InferenceRouterRevisionStatus
    routing: InferenceRouterRouting
    created_at: datetime.datetime
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        number = self.number

        status = self.status.value

        routing = self.routing.to_dict()

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "number": number,
                "status": status,
                "routing": routing,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.inference_router_routing import InferenceRouterRouting

        d = dict(src_dict)
        number = d.pop("number")

        status = InferenceRouterRevisionStatus(d.pop("status"))

        routing = InferenceRouterRouting.from_dict(d.pop("routing"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        inference_router_revision = cls(
            number=number,
            status=status,
            routing=routing,
            created_at=created_at,
            updated_at=updated_at,
        )

        inference_router_revision.additional_properties = d
        return inference_router_revision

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
