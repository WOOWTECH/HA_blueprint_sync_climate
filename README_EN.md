# SYNC | Multi-Climate Bidirectional Sync (HVAC Action → Mode + Temperature + Fan)

[![Home Assistant](https://img.shields.io/badge/Home%20Assistant-2024.1+-blue.svg)](https://www.home-assistant.io/)
[![Blueprint](https://img.shields.io/badge/Blueprint-Automation-green.svg)](https://www.home-assistant.io/docs/automation/using_blueprints/)

Synchronize multiple Climate entities bidirectionally. When any Climate's HVAC action changes, it automatically syncs HVAC mode, target temperature, and fan mode to all other selected Climate entities.

## Features

- **Bidirectional Sync**: When any Climate changes, automatically sync to other Climates
- **HVAC Action Mapping**:
  - `cooling` → `cool`
  - `heating` → `heat`
  - `idle` / `off` → `off`
- **Complete Sync Items**:
  - HVAC mode
  - Target temperature
  - Fan mode
- **Infinite Loop Prevention**: Built-in context checking mechanism
- **Additional Conditions Support**: Optional global conditions to restrict sync behavior

## Installation

### Method 1: Manual Installation

1. Copy `sync_climate.yaml` to Home Assistant's blueprints directory:
   ```
   /config/blueprints/automation/your_folder/sync_climate.yaml
   ```

2. Reload Automations or restart Home Assistant

### Method 2: Import via URL

1. Go to **Settings** → **Automations & Scenes** → **Blueprints**
2. Click **Import Blueprint**
3. Enter the blueprint URL

## Usage

1. Go to **Settings** → **Automations & Scenes** → **Automations**
2. Click **Create Automation**
3. Select **SYNC | Multi-Climate Bidirectional Sync (HVAC Action → Mode + Temperature + Fan)**
4. Select Climate entities to sync in **Climate List** (at least 2)
5. (Optional) Expand **Additional Global Conditions** to set conditions
6. Save the automation

## Input Parameters

| Parameter | Description | Required |
|-----------|-------------|----------|
| **Climate List** | Select Climate entities to sync (multi-select) | Yes |
| **Additional Global Conditions** | Add any condition type to restrict sync behavior | No |

## How It Works

```
Climate A changes → Trigger automation → Check hvac_action
                                              ↓
                                    Map hvac_action to hvac_mode
                                              ↓
                                    Sync to Climate B, C...
                                    (mode + temperature + fan)
```

### HVAC Action Mapping Table

| hvac_action | Mapped hvac_mode |
|-------------|------------------|
| `cooling`   | `cool`           |
| `heating`   | `heat`           |
| `idle`      | `off`            |
| `off`       | `off`            |

## Important Notes

1. **Select at least 2 Climate entities** for synchronization to work
2. Sync triggers based on **hvac_action** changes, not **hvac_mode**
3. Some Climate devices may not support certain hvac_modes
4. Recommended to test sync behavior in a test environment first

## Technical Specifications

- **Mode**: `restart` (new triggers cancel in-progress execution)
- **Max Exceeded**: `silent` (silently handle rate limiting)
- **Version**: v25.07.3

## Compatibility

- Home Assistant 2024.1 or newer
- Supports all standard Climate integrations

## License

MIT License

---

**Author**: WOOW TECH CO., LTD.
