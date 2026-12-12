import pytest
from ruamel.yaml.scalarstring import LiteralScalarString

from jsonyamlcore.values import get_at_path, is_schema_properties_path, parse_scalar, set_at_path


def test_integer_can_be_edited_to_float_and_literal_style_is_kept():
    assert parse_scalar("1.5", 1) == 1.5
    with pytest.raises(ValueError):
        parse_scalar("nan", 1)
    assert isinstance(parse_scalar("x\ny", LiteralScalarString("a")), LiteralScalarString)


def test_schema_properties_path_distinguishes_property_names_and_keywords():
    schema = {
        "properties": {
            "properties": {"type": "object", "properties": {}},
            "nested": {"items": {"properties": {}}},
        },
        "allOf": [{"properties": {}}],
        "default": {"properties": {}},
    }
    assert is_schema_properties_path(schema, ("properties",))
    assert not is_schema_properties_path(schema, ("properties", "properties"))
    assert is_schema_properties_path(schema, ("properties", "nested", "items", "properties"))
    assert is_schema_properties_path(schema, ("allOf", 0, "properties"))
    assert not is_schema_properties_path(schema, ("default", "properties"))


def test_path_get_set():
    data = {"a": [1, 2]}
    set_at_path(data, ("a", 1), 5)
    assert get_at_path(data, ("a", 1)) == 5
