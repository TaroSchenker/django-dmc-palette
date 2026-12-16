"""Reusable offline Django app for community DMC color validation, CIEDE2000 matching, and fabric geometry."""

from .palette import THIRD_PARTY_NOTICE, all_colors, get_color, nearest_colors, search_colors
from .fabric import calculate_fabric_size, estimate_floss, floss_meters
from .color import delta_e_76, delta_e_2000, hex_to_lab, hex_to_rgb

__version__ = "1.0.0"

__all__ = [
    "__version__",
    "THIRD_PARTY_NOTICE",
    "all_colors",
    "calculate_fabric_size",
    "delta_e_76",
    "delta_e_2000",
    "estimate_floss",
    "floss_meters",
    "get_color",
    "hex_to_lab",
    "hex_to_rgb",
    "nearest_colors",
    "search_colors",
]
