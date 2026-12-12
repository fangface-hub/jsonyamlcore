"""GUI-independent helpers for inspecting and editing document values."""

from __future__ import annotations

import json
import math
from collections.abc import Mapping
from typing import Any

def is_schema_properties_path(schema: Any, path: tuple[str | int, ...]) -> bool:
    """Distinguish a properties keyword from a property with that name."""
    schema_maps = {"properties", "patternProperties", "$defs", "definitions",
                   "dependentSchemas", "dependencies"}
    schema_values = {"additionalProperties", "unevaluatedProperties", "propertyNames",
                     "items", "additionalItems", "contains", "unevaluatedItems",
                     "not", "if", "then", "else", "contentSchema"}
    schema_lists = {"allOf", "anyOf", "oneOf", "prefixItems"}
    current = schema
    context = "schema"
    for index, part in enumerate(path):
        if context == "schema":
            if not isinstance(current, Mapping):
                return False
            if part == "properties" and index == len(path) - 1:
                return isinstance(current.get(part), Mapping)
            if part in schema_maps:
                context = "map"
            elif part in schema_lists:
                context = "list"
            elif part in schema_values:
                context = "list" if part == "items" and isinstance(current.get(part), list) else "schema"
            else:
                return False
        elif context == "map":
            context = "schema"
        elif context == "list":
            if not isinstance(part, int):
                return False
            context = "schema"
        current = current[part]
    return False


def type_name(value: Any) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, (int, float)):
        return "number"
    if isinstance(value, Mapping):
        return "object"
    if isinstance(value, (list, tuple)):
        return "array"
    return "string"


def scalar_text(value: Any) -> str:
    if value is None:
        return "null"
    if value is True:
        return "true"
    if value is False:
        return "false"
    return str(value)


def enum_label(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def is_scalar(value: Any) -> bool:
    return value is None or isinstance(value, (str, int, float, bool))


def enum_equal(left: Any, right: Any) -> bool:
    if isinstance(left, bool) or isinstance(right, bool):
        return type(left) is type(right) and left == right
    return left == right


def parse_scalar(text: str, current: Any) -> Any:
    if isinstance(current, str):
        # Keep ruamel scalar styles (literal/folded/quoted) when editing.
        return type(current)(text) if type(current) is not str else text
    if isinstance(current, bool):
        if text not in {"true", "false"}:
            raise ValueError("Enter 'true' or 'false'.")
        return text == "true"
    if current is None:
        if text != "null":
            raise ValueError("Enter 'null'.")
        return None
    if isinstance(current, int):
        try:
            return int(text)
        except ValueError:
            pass
        try:
            value = float(text)
        except ValueError as error:
            raise ValueError("Enter a number.") from error
        if not math.isfinite(value):
            raise ValueError("Enter a finite number.")
        return value
    if isinstance(current, float):
        try:
            value = float(text)
        except ValueError as error:
            raise ValueError("Enter a number.") from error
        if not math.isfinite(value):
            raise ValueError("Enter a finite number.")
        return value
    raise ValueError(f"Values of type {type_name(current)} cannot be edited.")


def get_at_path(data: Any, path: tuple[str | int, ...]) -> Any:
    value = data
    for part in path:
        value = value[part]
    return value


def set_at_path(
    data: Any, path: tuple[str | int, ...], value: Any
) -> Any:
    if not path:
        return value
    parent = get_at_path(data, path[:-1])
    parent[path[-1]] = value
    return data
