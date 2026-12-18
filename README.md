# Mammet Plugins

> [!NOTE]
> **AI disclosure:** This repository and the plugins it lists were created with the use of AI (Anthropic's Claude).

One custom repository for all of RancourousIvory's Dalamud plugins. Add it once and every plugin below appears in the plugin installer, including ones released later.

## Install

1. In game, type `/xlsettings` and open the **Experimental** tab.
2. Under **Custom Plugin Repositories**, paste this URL into an empty row, click **+**, tick **Enabled**, and **Save**:
   ```
   https://raw.githubusercontent.com/RancourousIvory/MammetPlugins/main/repo.json
   ```
3. Type `/xlplugins`, search for the plugin you want and install it. Updates arrive through the plugin installer like any other plugin.

Custom repositories aren't reviewed by the Dalamud team. Only add repositories you trust.

**Already added a plugin's own URL?** Dalamud updates a plugin from the URL it was installed from. Either keep the old URL, or remove it, uninstall the plugin and install it again from this one.

## Plugins

| Plugin | What it does |
|---|---|
| [Island Mammet](https://github.com/RancourousIvory/IslandMammet) | Island Sanctuary reminders, workshop planner and rank-up list |
| [CurrencyMammet](https://github.com/RancourousIvory/CurrencyMammet) | What to spend each in-game currency on |
| [Society Mammet](https://github.com/RancourousIvory/SocietyMammet) | Plans your allied society dailies |
| [Map Mammet](https://github.com/RancourousIvory/MapMammet) | A movable, resizable in-game map |

More plugins are on the way and will appear in the installer as they're released.

English game clients only, for now. For bugs and requests, open an issue on the plugin's own page.

## How it updates

Each plugin publishes its own `repo.json` when it's released. A scheduled workflow merges the ones listed in [plugins.txt](plugins.txt) into this repository's `repo.json` several times an hour. To add a plugin, add its repository name to that file.

## License

[GNU Affero General Public License v3.0](LICENSE). Each plugin has its own license and credits in its own repository.
