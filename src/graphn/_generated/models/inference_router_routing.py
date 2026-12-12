from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.inference_router_routing_mode import InferenceRouterRoutingMode
from ..models.inference_router_routing_pin_scope import InferenceRouterRoutingPinScope
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.inference_router_route import InferenceRouterRoute


T = TypeVar("T", bound="InferenceRouterRouting")


@_attrs_define
class InferenceRouterRouting:
    """The configuration model-gateway executes. The request-type table picks among models for the mode; the first route
    whose phrases match narrows the pool first.

        Attributes:
            models (list[str]):
            default_model (str | Unset): Defaults to the first model.
            mode (InferenceRouterRoutingMode | Unset):  Default: InferenceRouterRoutingMode.BALANCE.
            pin_scope (InferenceRouterRoutingPinScope | Unset):  Default: InferenceRouterRoutingPinScope.CONVERSATION.
            max_price_per_1m_output (float | Unset):
            routes (list[InferenceRouterRoute] | Unset):
    """

    models: list[str]
    default_model: str | Unset = UNSET
    mode: InferenceRouterRoutingMode | Unset = InferenceRouterRoutingMode.BALANCE
    pin_scope: InferenceRouterRoutingPinScope | Unset = (
        InferenceRouterRoutingPinScope.CONVERSATION
    )
    max_price_per_1m_output: float | Unset = UNSET
    routes: list[InferenceRouterRoute] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        models = self.models

        default_model = self.default_model

        mode: str | Unset = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode.value

        pin_scope: str | Unset = UNSET
        if not isinstance(self.pin_scope, Unset):
            pin_scope = self.pin_scope.value

        max_price_per_1m_output = self.max_price_per_1m_output

        routes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.routes, Unset):
            routes = []
            for routes_item_data in self.routes:
                routes_item = routes_item_data.to_dict()
                routes.append(routes_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "models": models,
            }
        )
        if default_model is not UNSET:
            field_dict["default_model"] = default_model
        if mode is not UNSET:
            field_dict["mode"] = mode
        if pin_scope is not UNSET:
            field_dict["pin_scope"] = pin_scope
        if max_price_per_1m_output is not UNSET:
            field_dict["max_price_per_1m_output"] = max_price_per_1m_output
        if routes is not UNSET:
            field_dict["routes"] = routes

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.inference_router_route import InferenceRouterRoute

        d = dict(src_dict)
        models = cast(list[str], d.pop("models"))

        default_model = d.pop("default_model", UNSET)

        _mode = d.pop("mode", UNSET)
        mode: InferenceRouterRoutingMode | Unset
        if isinstance(_mode, Unset):
            mode = UNSET
        else:
            mode = InferenceRouterRoutingMode(_mode)

        _pin_scope = d.pop("pin_scope", UNSET)
        pin_scope: InferenceRouterRoutingPinScope | Unset
        if isinstance(_pin_scope, Unset):
            pin_scope = UNSET
        else:
            pin_scope = InferenceRouterRoutingPinScope(_pin_scope)

        max_price_per_1m_output = d.pop("max_price_per_1m_output", UNSET)

        _routes = d.pop("routes", UNSET)
        routes: list[InferenceRouterRoute] | Unset = UNSET
        if _routes is not UNSET:
            routes = []
            for routes_item_data in _routes:
                routes_item = InferenceRouterRoute.from_dict(routes_item_data)

                routes.append(routes_item)

        inference_router_routing = cls(
            models=models,
            default_model=default_model,
            mode=mode,
            pin_scope=pin_scope,
            max_price_per_1m_output=max_price_per_1m_output,
            routes=routes,
        )

        return inference_router_routing
