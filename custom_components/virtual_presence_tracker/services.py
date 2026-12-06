"""The actions of the integration.

They are registered once with the integration instead of with a config entry,
so Home Assistant knows them while the entry is not loaded yet or fails to
load, and an automation that calls one is validated at startup. Each action
targets a tracker's "At home" switch, which carries it out.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

# Home Assistant 2026.12 replaced voluptuous with probatio and maps
# "import voluptuous" to it at runtime, so this import works on every
# supported version. The type checker runs against the latest Home Assistant
# and has to see the types that version expects.
if TYPE_CHECKING:
    import probatio as vol
else:
    import voluptuous as vol

from homeassistant.const import Platform
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers import config_validation as cv, service
from homeassistant.helpers.typing import VolDictType

from .const import (
    ANSWER_NO,
    ANSWER_YES,
    ATTR_ANSWER,
    ATTR_ANSWERED_BY,
    DOMAIN,
    PERSON_DOMAIN,
    SERVICE_ANSWER_LEFT_BEHIND,
    SERVICE_ANSWER_PROMPT,
    SERVICE_ANSWER_REMINDER,
    SERVICE_OPEN_LEFT_BEHIND,
    SERVICE_OPEN_PROMPT,
    SERVICE_OPEN_REMINDER,
)

ANSWER_SCHEMA: VolDictType = {
    vol.Required(ATTR_ANSWER): vol.In([ANSWER_YES, ANSWER_NO]),
    vol.Optional(ATTR_ANSWERED_BY): cv.entity_domain(PERSON_DOMAIN),
}

# Action name, its fields and the method of the switch that carries it out.
_ACTIONS: tuple[tuple[str, VolDictType | None, str], ...] = (
    (SERVICE_ANSWER_PROMPT, ANSWER_SCHEMA, "async_answer_prompt"),
    (SERVICE_OPEN_PROMPT, None, "async_open_prompt"),
    (SERVICE_ANSWER_REMINDER, ANSWER_SCHEMA, "async_answer_reminder"),
    (SERVICE_OPEN_REMINDER, None, "async_open_reminder"),
    (SERVICE_ANSWER_LEFT_BEHIND, ANSWER_SCHEMA, "async_answer_left_behind"),
    (SERVICE_OPEN_LEFT_BEHIND, None, "async_open_left_behind"),
)


@callback
def async_setup_services(hass: HomeAssistant) -> None:
    """Register the actions of the integration."""
    for name, schema, method in _ACTIONS:
        service.async_register_platform_entity_service(
            hass,
            DOMAIN,
            name,
            entity_domain=Platform.SWITCH,
            schema=schema,
            func=method,
        )
