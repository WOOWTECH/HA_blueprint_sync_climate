# SYNC | Multi-Climate Bidirectional Sync (Full Attribute Sync)

[![Home Assistant](https://img.shields.io/badge/Home%20Assistant-2024.1+-blue.svg)](https://www.home-assistant.io/)
[![Blueprint](https://img.shields.io/badge/Blueprint-Automation-green.svg)](https://www.home-assistant.io/docs/automation/using_blueprints/)

Synchronize multiple Climate entities bidirectionally. When any Climate's state changes, it automatically syncs HVAC mode and all attributes to all other selected Climate entities.

## Features

- **Bidirectional Sync**: When any Climate changes, automatically sync to other Climates
- **Complete HVAC Mode Support**: Supports all official Home Assistant HVAC modes (off, heat, cool, heat_cool, auto, dry, fan_only)
- **Complete Sync Items**:
  - HVAC mode
  - Target temperature
  - Fan mode
  - Swing mode
  - Horizontal swing mode
  - Preset mode
  - Target humidity
  - Temperature range (target_temp_high / target_temp_low for heat_cool mode)
- **Infinite Loop Prevention**: Built-in context checking mechanism
- **Additional Conditions Support**: Optional global conditions to restrict sync behavior

## Installation

### Method 1: Manual Installation

1. Copy `sync_climate.yaml` to Home Assistant's blueprints directory:
   ```
   /config/blueprints/automation/woowtech/sync_climate.yaml
   ```

2. Reload Automations or restart Home Assistant

### Method 2: Import via URL

1. Go to **Settings** → **Automations & Scenes** → **Blueprints**
2. Click **Import Blueprint**
3. Enter the blueprint URL

## Usage

1. Go to **Settings** → **Automations & Scenes** → **Automations**
2. Click **Create Automation**
3. Select **SYNC | Multi-Climate Bidirectional Sync (Full Attribute Sync)**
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
Climate A changes → Trigger automation → Check HVAC mode
                                              ↓
                                    Validate as valid hvac_mode
                                              ↓
                                    Sync to Climate B, C...
                                    (mode + temp + fan + swing + preset + humidity...)
```

### Supported HVAC Modes

| hvac_mode     | Description |
|---------------|-------------|
| `off`         | Off |
| `heat`        | Heating |
| `cool`        | Cooling |
| `heat_cool`   | Auto heat/cool (supports temperature range) |
| `auto`        | Full auto |
| `dry`         | Dehumidifying |
| `fan_only`    | Fan only mode |

### Difference Between hvac_mode and hvac_action

In Home Assistant, Climate entities have two commonly confused attributes:

| Attribute | Description | Controlled By |
|-----------|-------------|---------------|
| **hvac_mode** (entity state) | User's desired target mode | User |
| **hvac_action** | Device's current actual action | Device |

#### Example

```
User sets AC to "auto" mode
├── hvac_mode = "auto"     ← User's intent
└── hvac_action = "idle"   ← Device is idle (waiting for temperature change)

When room temperature rises:
├── hvac_mode = "auto"     ← Still in auto mode
└── hvac_action = "cooling" ← Device starts cooling
```

#### Why This Blueprint Uses hvac_mode

**Wrong approach (using hvac_action):**
```
User sets Climate A to "auto" mode
→ hvac_action = "idle" (device is idle)
→ Blueprint maps "idle" to "off"
→ Other Climates are turned OFF ❌
```

**Correct approach (using hvac_mode):**
```
User sets Climate A to "auto" mode
→ hvac_mode = "auto" (user's intent)
→ Blueprint syncs "auto" mode
→ Other Climates are also set to "auto" ✅
```

This blueprint uses the entity state (hvac_mode) directly for synchronization, ensuring it syncs the **user's intended setting** rather than the device's temporary action state.

## Important Notes

1. **Select at least 2 Climate entities** for synchronization to work
2. Sync triggers based on **entity state (hvac_mode)** changes
3. Some Climate devices may not support certain hvac_modes
4. Recommended to test sync behavior in a test environment first

## Technical Specifications

- **Mode**: `restart` (new triggers cancel in-progress execution)
- **Max Exceeded**: `silent` (silently handle rate limiting)

## Compatibility

- Home Assistant 2024.1 or newer
- Supports all standard Climate integrations

## License

MIT License

---

**Author**: WOOW TECH CO., LTD.
