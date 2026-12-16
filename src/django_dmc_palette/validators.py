"""Django validators for community DMC floss codes, hex colors, and cross-stitch fabric counts."""

from django.core.exceptions import ValidationError

from .color import normalize_hex
from .fabric import FABRIC_COUNTS
from .palette import get_color


def validate_dmc_code(value: str) -> None:
    """Validate that value matches a code in the 454-entry community DMC table."""
    if not isinstance(value, str) or get_color(value) is None:
        raise ValidationError(
            "Unknown community DMC floss code: %(value)s.",
            code="invalid_dmc_code",
            params={"value": value},
        )


def validate_hex_color(value: str) -> None:
    """Validate a #RGB or #RRGGBB hex color string."""
    try:
        normalize_hex(value)
    except ValueError as exc:
        raise ValidationError(str(exc), code="invalid_hex_color") from exc


def validate_fabric_count(value) -> None:
    """Validate a standard cross-stitch fabric count (6..40 threads/squares per inch)."""
    try:
        num = int(value)
    except (TypeError, ValueError) as exc:
        raise ValidationError("Fabric count must be an integer.", code="invalid_fabric_count") from exc
    if num not in FABRIC_COUNTS:
        raise ValidationError(
            "Unsupported fabric count: %(value)s. Expected one of %(allowed)s.",
            code="invalid_fabric_count",
            params={"value": value, "allowed": ", ".join(str(c) for c in FABRIC_COUNTS)},
        )
