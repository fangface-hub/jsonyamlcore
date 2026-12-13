# jsonyamlcore
GUI-independent JSON/YAML core, ported from [tkjsonyaml](https://github.com/fangface-hub/tkjsonyaml) for reuse by Qt and other front ends.

- `jsonyamlcore.codec`: load/dump JSON and round-trip YAML (comments preserved).
- `jsonyamlcore.schema`: JSON Schema validation, enums, defaults, property lookup.
- `jsonyamlcore.values`: scalar parsing, type names, path get/set, schema-path helpers.

## License and dependencies

jsonyamlcore is released under the [MIT License](LICENSE).

Runtime dependencies and their licenses:

| Package | Version | License |
| --- | --- | --- |
| [jsonschema](https://github.com/python-jsonschema/jsonschema) | >=4.26.0 | MIT |
| [ruamel.yaml](https://sourceforge.net/p/ruamel-yaml/) | >=0.19.1 | MIT |

Development-only dependency: [pytest](https://github.com/pytest-dev/pytest)
(MIT). Transitive dependencies (for example `attrs`, `referencing`,
`rpds-py`) keep their own licenses; list the full installed set with
`pip show <package>` or `uv pip list`.
