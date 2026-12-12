from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.inference_router_routing import InferenceRouterRouting


T = TypeVar("T", bound="InferenceRouterCreate")


@_attrs_define
class InferenceRouterCreate:
    """
    Attributes:
        name (str):
        routing (InferenceRouterRouting): The configuration model-gateway executes. The request-type table picks among
            models for the mode; the first route whose phrases match narrows the pool first.
        display_name (str | Unset):
    """

    name: str
    routing: InferenceRouterRouting
    display_name: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        routing = self.routing.to_dict()

        display_name = self.display_name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "routing": routing,
            }
        )
        if display_name is not UNSET:
            field_dict["display_name"] = display_name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.inference_router_routing import InferenceRouterRouting

        d = dict(src_dict)
        name = d.pop("name")

        routing = InferenceRouterRouting.from_dict(d.pop("routing"))

        display_name = d.pop("display_name", UNSET)

        inference_router_create = cls(
            name=name,
            routing=routing,
            display_name=display_name,
        )

        return inference_router_create
