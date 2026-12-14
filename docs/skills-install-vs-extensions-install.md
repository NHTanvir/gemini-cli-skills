# gemini skills install vs gemini extensions install

| | `gemini skills install` | `gemini extensions install` |
|---|---|---|
| Installs | One skill, from a Git repository or a local folder | A whole extension, which can bundle skills |
| Scope | `--scope user` or `--scope workspace` | Extension, loaded as a lower tier than user skills |
| Updates | Install again | `--auto-update` |
| Use for | Adding one skill you found | A curated set such as this pack |

Skills that come from an extension rank below your own user and workspace skills, so you can always override them.
