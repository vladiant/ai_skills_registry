# FUNDING.yml platform keys

Source: GitHub Docs, "Displaying a sponsor button in your repository".
Re-check the page if a platform seems missing, because the list grows.

| Key | Value format | Example | Multiple allowed |
| --- | --- | --- | --- |
| `github` | username or org | `github: [octocat, my-org]` | up to 4 |
| `patreon` | username | `patreon: octocat` | no |
| `open_collective` | collective slug | `open_collective: my-project` | no |
| `ko_fi` | username | `ko_fi: octocat` | no |
| `tidelift` | `platform/package` | `tidelift: npm/left-pad` | no |
| `community_bridge` | project name | `community_bridge: my-project` | no |
| `liberapay` | username | `liberapay: octocat` | no |
| `issuehunt` | username | `issuehunt: octocat` | no |
| `polar` | username | `polar: octocat` | no |
| `buy_me_a_coffee` | username | `buy_me_a_coffee: octocat` | no |
| `thanks_dev` | `u/gh/USERNAME` | `thanks_dev: u/gh/octocat` | no |
| `custom` | full URL(s) | `custom: ["https://example.com/donate"]` | up to 4 |

Tidelift platforms: `npm`, `pypi`, `rubygems`, `maven`, `packagist`, `nuget`.

Notes:

- Custom URLs must start with `http://` or `https://`; otherwise, GitHub treats
  them as relative paths.
- In a YAML list, quote any URL that contains a colon.
- An org or personal account can set a default Sponsor button for all its repos
  through a `.github` community health repository.
