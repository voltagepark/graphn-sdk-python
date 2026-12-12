from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.inference_router_routing import InferenceRouterRouting


T = TypeVar("T", bound="InferenceRouterUpdate")


@_attrs_define
class InferenceRouterUpdate:
    """A `display_name`-only update renames the router without a new revision.

    Attributes:
        expected_revision (int):
        display_name (str | Unset):
        routing (InferenceRouterRouting | Unset): The configuration model-gateway executes. The request-type table picks
            among models for the mode; the first route whose phrases match narrows the pool first.
    """

    expected_revision: int
    display_name: str | Unset = UNSET
    routing: InferenceRouterRouting | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        expected_revision = self.expected_revision

        display_name = self.display_name

        routing: dict[str, Any] | Unset = UNSET
        if not isinstance(self.routing, Unset):
            routing = self.routing.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "expected_revision": expected_revision,
            }
        )
        if display_name is not UNSET:
            field_dict["display_name"] = display_name
        if routing is not UNSET:
            field_dict["routing"] = routing

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.inference_router_routing import InferenceRouterRouting

        d = dict(src_dict)
        expected_revision = d.pop("expected_revision")

        display_name = d.pop("display_name", UNSET)

        _routing = d.pop("routing", UNSET)
        routing: InferenceRouterRouting | Unset
        if isinstance(_routing, Unset):
            routing = UNSET
        else:
            routing = InferenceRouterRouting.from_dict(_routing)

        inference_router_update = cls(
            expected_revision=expected_revision,
            display_name=display_name,
            routing=routing,
        )

        return inference_router_update
