"""Fake Climate platform with ALL modern climate entity attributes."""
from __future__ import annotations

from typing import Any

from homeassistant.components.climate import (
    ATTR_HVAC_MODE,
    ATTR_TARGET_TEMP_HIGH,
    ATTR_TARGET_TEMP_LOW,
    ClimateEntity,
    ClimateEntityFeature,
    HVACAction,
    HVACMode,
)
from homeassistant.const import ATTR_TEMPERATURE, UnitOfTemperature
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.typing import ConfigType, DiscoveryInfoType

DOMAIN = "fake_climate"

# All supported features for modern climate entity
SUPPORT_FLAGS = (
    ClimateEntityFeature.TARGET_TEMPERATURE
    | ClimateEntityFeature.TARGET_TEMPERATURE_RANGE
    | ClimateEntityFeature.TARGET_HUMIDITY
    | ClimateEntityFeature.FAN_MODE
    | ClimateEntityFeature.PRESET_MODE
    | ClimateEntityFeature.SWING_MODE
    | ClimateEntityFeature.TURN_OFF
    | ClimateEntityFeature.TURN_ON
    | ClimateEntityFeature.SWING_HORIZONTAL_MODE
)


async def async_setup_platform(
    hass: HomeAssistant,
    config: ConfigType,
    async_add_entities: AddEntitiesCallback,
    discovery_info: DiscoveryInfoType | None = None,
) -> None:
    """Set up the fake climate platform."""
    async_add_entities(
        [
            FakeClimate(
                unique_id="fake_ac_living_room",
                name="Fake AC Living Room",
                target_temperature=22.0,
                current_temperature=23.5,
                target_humidity=50,
                current_humidity=45,
                hvac_mode=HVACMode.HEAT,
                hvac_action=HVACAction.HEATING,
                fan_mode="auto",
                swing_mode="off",
                swing_horizontal_mode="off",
                preset_mode="home",
                target_temp_high=25.0,
                target_temp_low=18.0,
            ),
            FakeClimate(
                unique_id="fake_ac_bedroom",
                name="Fake AC Bedroom",
                target_temperature=24.0,
                current_temperature=25.0,
                target_humidity=55,
                current_humidity=50,
                hvac_mode=HVACMode.COOL,
                hvac_action=HVACAction.COOLING,
                fan_mode="low",
                swing_mode="vertical",
                swing_horizontal_mode="off",
                preset_mode="sleep",
                target_temp_high=26.0,
                target_temp_low=20.0,
            ),
            FakeClimate(
                unique_id="fake_ac_office",
                name="Fake AC Office",
                target_temperature=20.0,
                current_temperature=21.0,
                target_humidity=45,
                current_humidity=40,
                hvac_mode=HVACMode.OFF,
                hvac_action=HVACAction.OFF,
                fan_mode="medium",
                swing_mode="both",
                swing_horizontal_mode="on",
                preset_mode="none",
                target_temp_high=24.0,
                target_temp_low=19.0,
            ),
        ]
    )


class FakeClimate(ClimateEntity):
    """Representation of a fake climate device with ALL modern attributes."""

    _attr_has_entity_name = True
    _attr_should_poll = False
    _attr_temperature_unit = UnitOfTemperature.CELSIUS

    # All HVAC modes
    _attr_hvac_modes = [
        HVACMode.OFF,
        HVACMode.HEAT,
        HVACMode.COOL,
        HVACMode.HEAT_COOL,
        HVACMode.AUTO,
        HVACMode.DRY,
        HVACMode.FAN_ONLY,
    ]

    # All fan modes
    _attr_fan_modes = [
        "on",
        "off",
        "auto",
        "low",
        "medium",
        "high",
        "top",
        "middle",
        "focus",
        "diffuse",
    ]

    # All swing modes
    _attr_swing_modes = [
        "on",
        "off",
        "both",
        "vertical",
        "horizontal",
    ]

    # All horizontal swing modes
    _attr_swing_horizontal_modes = [
        "on",
        "off",
        "auto",
        "left",
        "center",
        "right",
        "wide",
    ]

    # All preset modes
    _attr_preset_modes = [
        "none",
        "eco",
        "away",
        "boost",
        "comfort",
        "home",
        "sleep",
        "activity",
    ]

    # Temperature limits
    _attr_min_temp = 16.0
    _attr_max_temp = 30.0
    _attr_target_temperature_step = 0.5

    # Humidity limits
    _attr_min_humidity = 30
    _attr_max_humidity = 80

    def __init__(
        self,
        unique_id: str,
        name: str,
        target_temperature: float,
        current_temperature: float,
        target_humidity: int,
        current_humidity: int,
        hvac_mode: HVACMode,
        hvac_action: HVACAction,
        fan_mode: str,
        swing_mode: str,
        swing_horizontal_mode: str,
        preset_mode: str,
        target_temp_high: float,
        target_temp_low: float,
    ) -> None:
        """Initialize the fake climate device."""
        self._attr_unique_id = unique_id
        self._attr_name = name
        self._attr_supported_features = SUPPORT_FLAGS

        # State attributes
        self._target_temperature = target_temperature
        self._current_temperature = current_temperature
        self._target_humidity = target_humidity
        self._current_humidity = current_humidity
        self._hvac_mode = hvac_mode
        self._hvac_action = hvac_action
        self._fan_mode = fan_mode
        self._swing_mode = swing_mode
        self._swing_horizontal_mode = swing_horizontal_mode
        self._preset_mode = preset_mode
        self._target_temp_high = target_temp_high
        self._target_temp_low = target_temp_low

    @property
    def current_temperature(self) -> float:
        """Return the current temperature."""
        return self._current_temperature

    @property
    def target_temperature(self) -> float:
        """Return the temperature we try to reach."""
        return self._target_temperature

    @property
    def target_temperature_high(self) -> float:
        """Return the highbound target temperature."""
        return self._target_temp_high

    @property
    def target_temperature_low(self) -> float:
        """Return the lowbound target temperature."""
        return self._target_temp_low

    @property
    def current_humidity(self) -> int:
        """Return the current humidity."""
        return self._current_humidity

    @property
    def target_humidity(self) -> int:
        """Return the humidity we try to reach."""
        return self._target_humidity

    @property
    def hvac_mode(self) -> HVACMode:
        """Return hvac operation ie. heat, cool mode."""
        return self._hvac_mode

    @property
    def hvac_action(self) -> HVACAction:
        """Return the current running hvac operation."""
        return self._hvac_action

    @property
    def fan_mode(self) -> str:
        """Return the fan setting."""
        return self._fan_mode

    @property
    def swing_mode(self) -> str:
        """Return the swing setting."""
        return self._swing_mode

    @property
    def swing_horizontal_mode(self) -> str:
        """Return the horizontal swing setting."""
        return self._swing_horizontal_mode

    @property
    def preset_mode(self) -> str:
        """Return the current preset mode."""
        return self._preset_mode

    def _update_hvac_action(self) -> None:
        """Update hvac_action based on hvac_mode."""
        mode_to_action = {
            HVACMode.OFF: HVACAction.OFF,
            HVACMode.HEAT: HVACAction.HEATING,
            HVACMode.COOL: HVACAction.COOLING,
            HVACMode.HEAT_COOL: HVACAction.IDLE,
            HVACMode.AUTO: HVACAction.IDLE,
            HVACMode.DRY: HVACAction.DRYING,
            HVACMode.FAN_ONLY: HVACAction.FAN,
        }
        self._hvac_action = mode_to_action.get(self._hvac_mode, HVACAction.IDLE)

    async def async_set_temperature(self, **kwargs: Any) -> None:
        """Set new target temperature."""
        if (temp := kwargs.get(ATTR_TEMPERATURE)) is not None:
            self._target_temperature = temp
        if (temp_high := kwargs.get(ATTR_TARGET_TEMP_HIGH)) is not None:
            self._target_temp_high = temp_high
        if (temp_low := kwargs.get(ATTR_TARGET_TEMP_LOW)) is not None:
            self._target_temp_low = temp_low
        if (hvac_mode := kwargs.get(ATTR_HVAC_MODE)) is not None:
            self._hvac_mode = hvac_mode
            self._update_hvac_action()
        self.async_write_ha_state()

    async def async_set_humidity(self, humidity: int) -> None:
        """Set new target humidity."""
        self._target_humidity = humidity
        self.async_write_ha_state()

    async def async_set_hvac_mode(self, hvac_mode: HVACMode) -> None:
        """Set new target hvac mode."""
        self._hvac_mode = hvac_mode
        self._update_hvac_action()
        self.async_write_ha_state()

    async def async_set_fan_mode(self, fan_mode: str) -> None:
        """Set new target fan mode."""
        self._fan_mode = fan_mode
        self.async_write_ha_state()

    async def async_set_swing_mode(self, swing_mode: str) -> None:
        """Set new target swing operation."""
        self._swing_mode = swing_mode
        self.async_write_ha_state()

    async def async_set_swing_horizontal_mode(self, swing_horizontal_mode: str) -> None:
        """Set new target horizontal swing operation."""
        self._swing_horizontal_mode = swing_horizontal_mode
        self.async_write_ha_state()

    async def async_set_preset_mode(self, preset_mode: str) -> None:
        """Set new preset mode."""
        self._preset_mode = preset_mode
        self.async_write_ha_state()

    async def async_turn_on(self) -> None:
        """Turn the entity on."""
        self._hvac_mode = HVACMode.HEAT_COOL
        self._update_hvac_action()
        self.async_write_ha_state()

    async def async_turn_off(self) -> None:
        """Turn the entity off."""
        self._hvac_mode = HVACMode.OFF
        self._hvac_action = HVACAction.OFF
        self.async_write_ha_state()
