from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.inference_router_route_match import InferenceRouterRouteMatch
from ..types import UNSET, Unset

T = TypeVar("T", bound="InferenceRouterRoute")


@_attrs_define
class InferenceRouterRoute:
    """
    Attributes:
        name (str):
        phrases (list[str]):
        models (list[str]):
        description (str | Unset):
        match (InferenceRouterRouteMatch | Unset):  Default: InferenceRouterRouteMatch.ANY.
    """

    name: str
    phrases: list[str]
    models: list[str]
    description: str | Unset = UNSET
    match: InferenceRouterRouteMatch | Unset = InferenceRouterRouteMatch.ANY

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        phrases = self.phrases

        models = self.models

        description = self.description

        match: str | Unset = UNSET
        if not isinstance(self.match, Unset):
            match = self.match.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "phrases": phrases,
                "models": models,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if match is not UNSET:
            field_dict["match"] = match

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        phrases = cast(list[str], d.pop("phrases"))

        models = cast(list[str], d.pop("models"))

        description = d.pop("description", UNSET)

        _match = d.pop("match", UNSET)
        match: InferenceRouterRouteMatch | Unset
        if isinstance(_match, Unset):
            match = UNSET
        else:
            match = InferenceRouterRouteMatch(_match)

        inference_router_route = cls(
            name=name,
            phrases=phrases,
            models=models,
            description=description,
            match=match,
        )

        return inference_router_route
