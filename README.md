# jsonyamlcore
GUI-independent JSON/YAML core, ported from [tkjsonyaml](https://github.com/fangface-hub/tkjsonyaml) for reuse by Qt and other front ends.

- `jsonyamlcore.codec`: load/dump JSON and round-trip YAML (comments preserved).
- `jsonyamlcore.schema`: JSON Schema validation, enums, defaults, property lookup.
- `jsonyamlcore.values`: scalar parsing, type names, path get/set, schema-path helpers.
