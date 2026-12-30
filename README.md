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

## API ドキュメント

[API ドキュメント](https://fangface-hub.github.io/jsonyamlcore/)では、docstrings から生成した公開 API リファレンスを参照でき、PDF もダウンロードできます。GitHub Release の公開時に HTML と PDF を生成して GitHub Pages に公開します。`API documentation` ワークフローは手動でも実行できます。初回公開前に、リポジトリの Settings > Pages で Source を **GitHub Actions** に設定してください。

### ローカルでの生成

Python 3.12 以降、[uv](https://docs.astral.sh/uv/)、`latexmk` と LaTeX パッケージが必要です。Ubuntu では次のコマンドで LaTeX を用意できます。

```bash
sudo apt-get update
sudo apt-get install -y make latexmk texlive-latex-recommended texlive-latex-extra texlive-fonts-recommended texlive-plain-generic
```

リポジトリのルートで、以下のスクリプトを実行します。uv が `uv.lock` に従って Sphinx を用意し、警告をエラーとして HTML と PDF を生成します。

```bash
bash docs/build.sh
```

Windows では PowerShell から実行します。

```powershell
./docs/build.ps1
```

HTML は `docs/_build/html/index.html`、PDF は `docs/_build/html/jsonyamlcore.pdf` に出力されます。
